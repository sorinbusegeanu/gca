# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $610 by 76.4s (normalized 0.1059), then the game returned to its menu; the end screen confirms $610. Scoring was absent through 34.6s, then rose steadily to 610, followed by a long plateau from 76.4–89.2s. The run lost its active game before ending, and the final portion produced only $80 after the score reset. Outcome attribution per execution is unavailable, so which exact actions earned kills is uncertain.
Evidence: health-step-121, health-step-261, health-step-306, health-step-311, health-step-341, gga-1:asteroid_capitalist:1708

#### Recovery

One start was confirmed, averaging 18.1s; no restart was recorded. A Play click occurred near the end, but the next long fly-and-shoot execution is unconfirmed and evidence shows only a reset/new game score, so restart effectiveness is uncertain. The slow initial start and late restart consumed valuable run time.
Evidence: 7f4829308bb04cf09c21f534f3643ad4, 7a1a995b705c4c6ab9e40cff70ceb0e6, 862accd49c7d4c5b9d32f176dece746b, 7493e988a2124cd6a1099dd5e15bd6fe, health-step-311, health-step-336

#### Execution

Physical execution was mostly reliable (48 completed steps; 2 validation failures, 0 execution failures). Confirmed sustained W+fire/aiming and stationary fire coincided with the main scoring window, but causality per action is not established. Repeated directional key-only inputs and several aim/fire variations occurred while score remained $0; these are ineffective as score-producing patterns in that interval, not necessarily mechanically ineffective. Large repeated chunks lacked direct outcome review; gameplay outcome assessment coverage was 0/41. Two proposed scripts, aim_and_fire and fly_and_shoot, were rejected by validation.
Evidence: 05a6f9c4554e4d0fbc7e7256c91ec2f2, bf1b0793240c4c058b1289f6559b3f41, 8e7bf72e28ff40b298aeccb33e58a159, d8840e10061d4c2faee1c1640841a7dc, 7493e988a2124cd6a1099dd5e15bd6fe, health-step-121

#### Strategic LLM

Strategic advice correctly identified controls, enemy clusters, aiming, and continuous fire, but acted slowly (mean response latency 6.90s; p95 7.94s), relied on stale source frames, and did not consistently adapt. The recommendation to aim right at a right-side enemy cluster was directionally specific, but the generated aim_and_burst had no movement and source screenshot availability was incomplete; its score contribution is unverified. One 502 failure and one unanswered request further reduced strategic coverage.
Evidence: 7b121692eb9b44fbafc81375447bbfb2, 59488d080f6842e9af62478f456e9728, strategic_memory, strategic_llm

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. Screenshots show a menu/start state and an end screen with $610, but no supplied failure text; exact cause/timing of the game ending is unknown.
Evidence: gameplay_failure_metrics, gga-1:asteroid_capitalist:1708

#### Memory

Strategic memory retained useful control, objective, score/lives, and enemy-location context across responses. It also repeated old positional details and the $0 state after score had begun increasing, and execution-history entries sometimes described actions as pending/unverified despite deterministic confirmation elsewhere. Treat spatial facts as time-sensitive; memory contribution to score cannot be isolated.
Evidence: strategic_memory, 9896fb19ec3147a4acbb340b6a59f01c, 59488d080f6842e9af62478f456e9728

#### Prioritized recommendations

1. Start immediately and verify transition to active play; avoid spending ~18s on startup and do not restart near the time limit unless enough time remains to score. (evidence: 7f4829308bb04cf09c21f534f3643ad4, health-step-121, 862accd49c7d4c5b9d32f176dece746b)
2. Use short, adaptive cycles: aim at the current enemy cluster, hold fire while moving to evade, then check score/lives and retarget. Avoid long fixed aim or movement chunks after score plateaus or lives fall. (evidence: health-step-261, health-step-306, gga-1:asteroid_capitalist:1432, input_activity)
3. Replace repeated key-only and center-aim trials with verified combined movement+fire patterns; measure score and lives before/after each pattern before retaining it. (evidence: health-step-121, health-step-126, gameplay_outcome_metrics, script_changes)
4. Reduce strategic latency and enforce fresh screenshot/context for spatial recommendations; distinguish proposed/generated scripts from validated, executed scripts and handle 502/unanswered requests without blocking play. (evidence: strategic_llm, recommendation_freshness_metrics, 7b121692eb9b44fbafc81375447bbfb2, 59488d080f6842e9af62478f456e9728)

### blarglike

**Status:** complete

#### Gameplay

Very low score: raw 1 (normalized 0.00111). The run stayed on Floor 1 and at 1 nutrient by its end; the visible stairs were not reached. Initial play gathered a second nutrient, raising score to 2, but that progress was lost after restart. Battery was repeatedly spent on broad directional exploration and repeated movement without a verified goal/result; by the final screenshot it was 10/50 with score 1. No per-execution effectiveness labels exist, so exact effective/ineffective action classifications are uncertain. The initial `ArrowUp`/`ArrowDown`/`ArrowLeft`/`ArrowRight` inputs appear to have produced progress, but screenshots alone cannot establish causality.
Evidence: gga-1:blarglike:500, gga-1:blarglike:812, gga-1:blarglike:1660, gga-1:blarglike:1980, health-step-21, health-step-101

#### Recovery

Start and restart were both confirmed. Start averaged 2.33s; restart averaged 6.67s. Restart occurred around 60.8s, followed by score reset to 0 at 66s and score 1 at 67.4s. This indicates a new run began, but the reason for restarting and whether it was strategically beneficial are uncertain; net result was a lower score than the pre-restart peak of 2.
Evidence: cdcd0ddb8ceb4c3db292b59a089af3b0, fe77905122b9470fa092a8e807a3be50, health-step-216, health-step-236, health-step-241

#### Execution

Physical input execution was mostly reliable: 104 completed and confirmed steps, 1 unverified, and no execution failures. However, 4 proposed directional exploration scripts were rejected by validation, and many actions were repeated in same-direction chunks; the trace flags these patterns for visual checking, not as proven ineffective. Every move costs battery, so repeated exploration is costly absent a confirmed resource or stairs result.
Evidence: step_status_counts, explore_up, explore_down, explore_left, explore_right, 6e43ae12be5e48808d5d3de817a36b6c, b1a82d4bc4b445afb10c6db4cc8ed8a8, battery

#### Strategic LLM

Strategic advice was mixed and often insufficiently grounded or actionable. The early advice correctly identified the score formula and urged nutrient collection, battery management, and reaching stairs; the first strategic response recommended Down then Left based on a screenshot. Later advice repeatedly recommended exploration or generic goals despite low battery, used inconsistent state estimates, and sometimes misidentified stairs/items. One response took 5.4s and reused a source screenshot/state from 7.6s; subsequent recommendations likewise repeatedly acted on older observations. The trace does not establish the score effect of individual recommendations.
Evidence: ece6eb0d4da94ff8a270e185eab4d31f, 184321b43d294dde8e58c160299186d8, 7a30c191a0fe4f1382221d6dbc564e10, 0ea9233172d144139adfc5f99dd0241d, 125ec92b372b404dbe763abfe760f732, 312dedb55ca849a6b453d5c9a84f8d4b, strategic_llm

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. Thus no specific in-run failure message can be attributed; the supplied controls say battery depletion ends the run and displays a mission-success/restart prompt, but the trace does not confirm that this prompt was captured.
Evidence: gameplay_failure_metrics, game_context

#### Memory

Strategic memory retained useful mechanics (score = floor × nutrients, moves consume battery, and flowers/batteries/stairs are objectives). Its state and spatial details were not reliably retained: reported battery, nutrient count, player position, and stairs/item identities conflict across updates. Treat specific coordinates and current-state claims as uncertain; refreshed observations should supersede them.
Evidence: ece6eb0d4da94ff8a270e185eab4d31f, 184321b43d294dde8e58c160299186d8, f34d3338208e4d94919aca071b160300, 125ec92b372b404dbe763abfe760f732, strategic_memory

#### Prioritized recommendations

1. Replace blind/repeated directional exploration with screenshot-grounded, one-step routing: identify player, nearest flower/battery/stairs, choose a short path, then reobserve before continuing. Stop and reroute when movement appears blocked; this directly targets the score loss from battery-consuming wandering. (evidence: objective_indicator_metrics, input_activity, gga-1:blarglike:500, gga-1:blarglike:812, gga-1:blarglike:1980)
2. Make battery pickup collection an explicit survival constraint and reserve enough moves to reach stairs; avoid pursuing distant nutrients when the remaining battery cannot support a return/exit route. (evidence: game_context, gga-1:blarglike:812, gga-1:blarglike:1120, gga-1:blarglike:1980)
3. Use fresh screenshots/state for every strategic decision and reject stale coordinate plans; reconcile resource counts with visible HUD before selecting actions. (evidence: strategic_memory, strategic_performance_metrics, 125ec92b372b404dbe763abfe760f732, 312dedb55ca849a6b453d5c9a84f8d4b)
4. Do not restart solely because score is low; restart only after confirming the run is unrecoverable and expected score cannot improve. The observed restart reset a score-2 run and ended at score 1. (evidence: health-step-216, health-step-236, health-step-241, benchmark_score)
5. Resolve the four validation-rejected exploration scripts and preserve verified single-key movement; do not conflate validation rejection with physical input failure, since the listed physical steps were confirmed. (evidence: script_execution, step_status_counts)

### cavebots

**Status:** complete

#### Gameplay

Score was 90 seconds (0.15 normalized), then plateaued for the remainder of the 100-second trace; the mutant base was not destroyed. The run repeatedly dug without establishing resource income: Iron and Stone remained 0 in supplied state descriptions, and no factory/defense progression is evidenced. The turret attempt is not verified as a successful build. Outcome labels are unavailable, so individual actions cannot reliably be called effective or ineffective from pixel changes alone. Hypothesis: repeated digging at invalid, unreachable, or stale targets consumed time while the Core remained exposed.
Evidence: health-step-311, health-step-316, stop-final, gga-1:cavebots:4, gga-1:cavebots:420, gga-1:cavebots:1252, gga-1:cavebots:1512, gga-1:cavebots:1780, gga-1:cavebots:1992, gga-1:cavebots:1996, cbd0f91217d948539f00d8cf4cbd9570, gameplay_outcome_metrics

#### Recovery

One restart opportunity began at 95 s, but the trace ends on the main menu with no confirmed restart; start/restart metrics report 0 counted starts and 0 restarts, with 1 started and 0 confirmed. Thus recovery effectiveness is unproven. The terminal menu screenshot corroborates that gameplay was no longer active, but does not establish why the battle ended.
Evidence: start_restart_metrics, 36ccac0b498a43da84cce0d6b21d5399, 20151e749c364a029490a52246f87492, gga-1:cavebots:1992, gga-1:cavebots:1996

#### Execution

Input delivery was mostly reliable (89 completed steps, 1 unverified; no execution failures), but 11 scripts failed validation. Repeated fixed-position clicks and long sequences continued despite no verified resource gain; several strategic dig scripts were physically confirmed, but their gameplay effect is unknown. The trace also shows an unverified initial PLAY click and a later restart click that did not yield a confirmed new battle.
Evidence: script_execution, step_status_counts, validation_failure_count, start-click-play-6fa75a15877b, 20151e749c364a029490a52246f87492, input_activity, gameplay_outcome_metrics

#### Strategic LLM

The LLM offered useful high-level priorities—dig only reachable adjacent blocks, collect resources, then build generators and defenses—and recognized the “can't dig here”/“Unreachable block” constraint. Contribution was weakly demonstrated: 12 requests yielded 11 responses, average latency 7.75 s (p95 9.88 s); recommendations often became repeated fixed-coordinate dig scripts, and evidence lists no execution-correlated recommendation outcome measurements. Some plans contradicted later findings (eastward digging versus avoiding indestructible boundary), suggesting weak adaptation; whether any recommendation directly improved score is uncertain.
Evidence: strategic_llm, strategic_performance_metrics, 45abd9e7e51a4d6e99ea9da7fdfc99f1, 0756294b027f413f86a38a8bb08d2373, a075e7477e0b42feacdbc4655fa4c0b1, 9e99762766c846a5b957c5313c140ece, acd774c9a2ff4b19b6d36c09725d6a2d, 34da80a93ee24b2d9d67478374104084

#### OCR

No OCR-recognized failure messages or structured failure-message counts were captured. Correlated screenshots visibly show “Unreachable block”; strategic findings also report “can't dig here” / “cant dig here.” These are supplied visual/strategic observations, not OCR-counted events, so frequency and exact action attribution remain uncertain.
Evidence: gameplay_failure_metrics, gga-1:cavebots:420, gga-1:cavebots:472, 45abd9e7e51a4d6e99ea9da7fdfc99f1, 0756294b027f413f86a38a8bb08d2373, b0069ee8760f4167b89d2b5d545b7a0b

#### Memory

Useful retained memory included the Core/tunnel location, zero Iron/Stone, reachable-adjacent-block digging constraint, and later the indestructible boundary warning. However, memory did not reliably stop repeated invalid-position attempts or converge on a verified build/defense sequence; screenshots/state measurements do not confirm that generators or a turret were successfully built. Net benefit to score is not established.
Evidence: 45abd9e7e51a4d6e99ea9da7fdfc99f1, 0756294b027f413f86a38a8bb08d2373, a075e7477e0b42feacdbc4655fa4c0b1, b0c5ba2d1fd3471bbbfd80f94d94ffc5, acd774c9a2ff4b19b6d36c09725d6a2d, strategic_memory, objective_indicator_metrics

#### Prioritized recommendations

1. Make actions state- and result-gated: target a visibly reachable adjacent block, execute one dig, then re-observe before changing coordinates or repeating. Stop repeating a target after an unreachable/invalid indication; prioritize obtaining resources over exploratory digging. (evidence: gga-1:cavebots:420, gga-1:cavebots:472, 45abd9e7e51a4d6e99ea9da7fdfc99f1, 0756294b027f413f86a38a8bb08d2373, gameplay_outcome_metrics)
2. After resource acquisition, verify generator placement and resource/energy changes, then build defenses (and factory only when affordable) before spending further time on long tunnels. The current trace does not establish successful generator or turret construction. (evidence: eac8eb8ad4c14a0ab1ce1def8b991280, b0c5ba2d1fd3471bbbfd80f94d94ffc5, objective_indicator_metrics, gga-1:cavebots:1252, gga-1:cavebots:1512)
3. Reduce script-validation failures and avoid stale, repeated fixed-coordinate plans; validate coordinates and required input sequence against the current view, then use short adaptive batches with checkpoints. (evidence: validation_failure_count, rejected_script_ids, script_changes, strategic_requests, strategic_performance_metrics)
4. Treat a restart as successful only after confirming the battle screen and a reset score/timer; do not spend remaining time on a restart click without verifying the resulting state. (evidence: start_restart_metrics, 20151e749c364a029490a52246f87492, gga-1:cavebots:1992, gga-1:cavebots:1996)

### off_line

**Status:** complete

#### Gameplay

Score remained very low (final 6; normalized 0.0487). Samples show short bursts of score growth followed by sharp resets, consistent with repeated deaths; the player was often visibly centered on the vertical line, but later hazards cluster near it. The trace does not establish which individual steering action caused each loss. Action outcomes are unassessed: no score/health deltas or reviewed before/after pairs were available.
Evidence: health-step-1, health-step-51, health-step-66, health-step-186, health-step-201, health-step-241, health-step-311, health-step-321, health-step-356, health-step-421, gga-1:off_line:612, gga-1:off_line:856, gga-1:off_line:1992, gga-1:off_line:1996

#### Recovery

Start/restart inputs were reliably confirmed (1 start, 13 restarts; 14/14 confirmed). Initial start averaged 0.81 s, while restarts averaged 3.55 s, with several taking about 5.8–7.0 s. Despite frequent restarts, score recovery was limited; the data does not show whether delay or restart policy caused the low score.
Evidence: 29a544ae6d1c49158d4ecabfad399631, 17e730b9eb554c149bd38648ac2d2f84, ff38c7fe63e44988af529aa585e1b11e, 6ee9c0e5dfb44c4f9256d238501b5324, 1f455cbe3ee44ffbb9a1a035739b6487

#### Execution

Execution was generally reliable: 191 completed steps, no validation or execution failures, and 99.5% physical-execution coverage; one final step was unverified. Input patterns included repeated 200 ms holds of the same direction or diagonal, sometimes for 5–12 consecutive executions, plus brief idle periods. These patterns cannot be labeled effective or ineffective from the metrics alone; outcome assessment coverage was zero.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, 682c4caea7e94e61a6ad431cb9434677

#### Strategic LLM

There were 15 strategic requests, 9 responses, no recorded errors, and mean response latency about 1.47 s (p95 2.11 s). No strategic requests or recommendations were supplied for correlation with gameplay, so quality and score contribution are unknown.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. The start-screen instructions explicitly say to stay on the green line, collect blue squares for health, and avoid orange squares; no failure message or target coordinates are available.
Evidence: gga-1:off_line:4, gameplay_failure_metrics, current_state_metrics

#### Memory

No strategic memory entries were supplied or recorded; there is no evidence of useful retained memory or its effect on play.
Evidence: strategic_memory, strategic_requests

#### Prioritized recommendations

1. Prioritize continuous line-following with frequent visual checks and shorter corrective steering intervals; avoid prolonged repeated holds until their effect is measured. This targets the repeated score collapses, while exact causes remain uncertain. (evidence: health-step-51, health-step-66, health-step-186, health-step-201, health-step-241, health-step-311, health-step-321, input_activity)
2. Use screenshot-correlated score/health tracking to test directional and diagonal actions, then retain only patterns that measurably extend time on the line and avoid orange hazards. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, gga-1:off_line:1992, gga-1:off_line:1996)
3. Reduce restart overhead by confirming death/state promptly and issuing one restart input rather than repeatedly probing; current restart count is high and average delay is materially longer than initial start. (evidence: start_restart_metrics, gameplay_failure_metrics)
4. Record and reuse any validated game-specific steering pattern; no retained strategic memory is evidenced in this run. (evidence: strategic_memory, strategic_requests)

## Cross-game assessment

**Status:** complete

### Common harness defects

- All games show zero pixel, score-change, health-change, and resource-change coverage in deterministic execution measurements; this prevents reliable per-action outcome attribution. Improve before/after capture and correlate each action with authoritative state deltas rather than inferring effects from screenshots.
- Strategic recommendations have no execution correlation in any game, and latency is substantial in asteroid_capitalist, blarglike, and cavebots. Keep play moving while advice is pending; gate spatial plans on fresh observations and track whether executed advice changed score/resources.
- Startup/restart confirmation is inconsistent: cavebots ended with a restart unconfirmed, while off_line restarted 13 times despite limited score recovery. Verify state transitions and avoid spending remaining time on unconfirmed recovery.

### Game-specific problems

- asteroid_capitalist: Only 0.1059 normalized score, with a slow confirmed start (~18.1s), a long scoring plateau, then an apparent return to menu and late score reset. Two prominent scripts were rejected by validation. Do not attribute the ending or score reset to a particular action without stronger evidence.
- blarglike: Lowest score (0.00111 normalized); the run remained on Floor 1, failed to reach stairs, and ended below its pre-restart score peak. Directional scripts were rejected even though their physical inputs were confirmed; battery-consuming exploration lacked verified routing outcomes.
- cavebots: Score plateaued at 90 (0.15 normalized) from ~91s onward, with no verified resource income or successful generator/turret progression. Eleven scripts failed validation, repeated digging continued despite unreachable-block indications, and the late restart was unconfirmed.
- off_line: Score growth repeatedly reset and final raw score was 6 (0.0487 normalized), despite reliable execution. Long repeated directional/diagonal holds and 13 restarts did not produce strong recovery; exact death causes remain unproven.

### Transferable gameplay knowledge

- Separate control mechanics from game strategy: physical inputs were mostly delivered reliably, but confirmed delivery does not establish useful gameplay effect.
- Use a short observe-act-check loop. Reobserve after movement, digging, firing, or building; stop repeating a target/pattern when the relevant score, resource, health, or position evidence does not improve.
- Treat spatial and HUD memory as perishable. Refresh the screenshot and reconcile visible resource/state indicators before using coordinates or continuing a route.
- Recovery should be state-gated: confirm death/menu, restart once, and verify active play before resuming. Avoid late or repeated restarts unless expected remaining score justifies the time cost.

### Script consolidation decisions

- Consolidate blarglike's four rejected directional exploration scripts into validated single-direction primitives and a state-aware routing policy; rejection is a validation issue, not evidence that the physical keys fail.
- For cavebots, replace numerous coordinate-specific dig variants with a small set of parameterized, reachability-checked actions: one adjacent dig, verify result, then retarget. Keep build actions only when resource prerequisites and placement success can be checked.
- For asteroid_capitalist, retire unvalidated long fixed sequences as default policies. Retain short movement/fire primitives, validated only through score/lives checks; do not equate registration or execution with effectiveness.
- For off_line, consolidate repeated directional/diagonal variants into a small steering controller with frequent visual correction. Preserve reliable start/restart inputs, but remove repeated restart probes without confirmed death-state transitions.

### Prioritized recommendations

- P1 — Repair deterministic outcome instrumentation across all games: capture score/health/resource and relevant state before and after each action batch. This is the broadest blocker to selecting score-improving scripts and distinguishing execution from effectiveness.
- P2 — Apply short, state-gated action loops. Highest immediate targets: route blarglike toward nutrients, battery pickups, and stairs; in cavebots, dig only reachable adjacent blocks, verify resource gain, then establish generator/defense progression; in off_line, correct line position frequently while avoiding orange hazards.
- P3 — Fix validation and policy bloat where it blocks useful actions: resolve rejected blarglike exploration and asteroid scripts, and replace cavebots' 11 rejected/fixed-coordinate dig scripts with validated parameterized actions. Keep script catalogs small and evidence-backed.
- P4 — Improve lifecycle efficiency: confirm active play after startup, restart only on verified terminal state, and avoid late restarts. Prioritize asteroid_capitalist's ~18s startup and off_line's 13 restarts; cavebots' final restart needs explicit confirmation.
- P5 — Reduce dependence on slow or stale strategic advice. Use asynchronous/nonblocking recommendations, fresh screenshots for spatial decisions, and explicit execution-outcome correlation; prioritize this especially for asteroid_capitalist, blarglike, and cavebots.

## Deterministic evidence and metrics

## asteroid_capitalist — v3313-20261223_012759-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 1 change(s) across player_ship: 1 increased and 0 decreased; maximum values changed in 0 reading(s); 1 change(s) overlap verified script executions. Progress attribution: 0 passive, 1 action-associated, and 0 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 75.7 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3313-20261223_012759-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 73 change(s) across Battery: 9 increased and 63 decreased; maximum values changed in 1 reading(s); 73 change(s) overlap verified script executions. Progress attribution: 0 passive, 66 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 93.7 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3313-20261223_012759-gcastarter_r01_03_cavebots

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

- Average findings length: 96.2 words across 10 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3313-20261223_012759-gcastarter_r01_04_off_line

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
| asteroid_capitalist | 18.07s | N/A | 18.07s | 1 | 0 |
| blarglike | 2.33s | 6.67s | 4.50s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | 0.81s | 3.55s | 3.35s | 14 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0957 | 10.3458 | 10.3458 | 10 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.4320 | 97.7356 | 97.7356 | 14 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.1114 | 10.3135 | 10.3135 | 10 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 7.0337 | 14.8204 | 14.8204 | 13 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
