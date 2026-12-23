# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

One 100-second run finished at $60 (normalized 0.0868). Score stayed at $0 until 29.6s, rose to $500 by 69.8s, plateaued through 85.2s, then the displayed score reset to $0 at 88.2s and reached $60 by the end. The trace does not establish why the score reset; the later screenshot shows gameplay again with enemies and seven visible life icons. Outcome assessment is limited: 0/41 eligible executions were assessed, despite 52 confirmed physical steps overall. Early repeated firing and movement produced little measured score progress; later progress occurred during active fire/movement, but pixel changes alone cannot attribute kills to specific actions.
Evidence: benchmark_score.scoring_records, gameplay_outcome_metrics, trace_metrics.script_execution, score_progression, gga-1:asteroid_capitalist:1996, gga-1:asteroid_capitalist:1696

#### Recovery

Start and restart were both confirmed: one start averaged 6.32s and one restart 2.19s. The restart followed the score reset/menu state around 85–88s, but evidence does not confirm what caused that transition. Repeated Play clicks around 78–84s occurred while the score was still $500; they did not prevent the later menu transition and may have been mistimed. Avoid repeated clicks without confirming the menu; after confirmed game over, restart promptly and resume firing.
Evidence: start_restart_metrics, gga-1:asteroid_capitalist:1664, gga-1:asteroid_capitalist:1696, executions

#### Execution

Input delivery was generally reliable (52 completed steps, zero execution failures), but 9 script validations failed and 2 late aim_and_fire_low steps remained pending/unconfirmed. The initial click/fire attempts were partly too short: aim_and_fire_low requested 500ms but ran 200ms in one early step. Long holds were executed in chunks; however, repeated holds without fresh targeting persisted through plateaus. The most clearly productive observed pattern is the combined move-right-and-fire window, followed by several aim-and-fire and fly-up-and-fire intervals during which score increased; per-action causality remains unproven. Stationary center/low fire and long fly-up-and-fire also coincided with stretches of flat score.
Evidence: trace_metrics.script_execution, executions, input_activity.repeated_action_candidates_requiring_visual_result_check, score_progression

#### Strategic LLM

Recommendations correctly identified the core mechanics and advocated aiming at enemy clusters while firing, with movement for positioning. But strategic value was weakly verified: recommendations were often delayed (median source-to-execution 15.5s), 12 spatial recommendations were stale, and only 1 of 16 correlated executions was non-spatial. The earliest advice to aim right was based on an old frame; later advice repeated generic targeting/movement and did not reliably adapt to the score plateau. One strategic request failed with HTTP 502 and one was unanswered. These limitations make contribution uncertain, rather than proving the advice itself ineffective.
Evidence: recommendation_freshness_metrics, strategic_requests, trace_metrics.strategic_llm, metrics.strategic_performance_metrics

#### OCR

OCR captured the start-screen instructions: WASD/arrow keys to move and mouse to aim/shoot; screenshot evidence also shows the $500 completion screen and the Play button. OCR was noisy for game-state symbols and score indicators, so the numeric trace progression is more dependable. No failure messages were detected; 2,610 recognized OCR regions await strategic classification, meaning absence of detected messages is not proof that no failure text appeared.
Evidence: representative_ocr_messages, gameplay_failure_metrics, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1696

#### Memory

Strategic memory retained useful mechanics, score/lives estimates, enemy-cluster observations, and submitted execution history. It also preserved unverified visual interpretations (enemy positions, lives, and likely aim efficacy) and carried them forward after the scene changed; one later recommendation referenced an old frame and stale spatial information. Retain the mechanics and confirmed score history, but refresh spatial/life state from each current screenshot and distinguish observation from hypothesis.
Evidence: strategic_memory, recommendation_freshness_metrics, representative_screenshots

#### Prioritized recommendations

1. Improve objective and life-state monitoring, and explicitly verify menu/game-over before restarting. Trigger a controlled restart only after confirmed game over; the run lost the $500 displayed score and ended at $60, although the reset cause is unknown. (evidence: score_progression, start_restart_metrics, gga-1:asteroid_capitalist:1696, gga-1:asteroid_capitalist:1996)
2. Shorten the strategic observe-decide-act loop and invalidate spatial advice when the source frame is stale. Re-aim at the currently visible enemy cluster rather than replaying a cached location; target completion latency and freshness, not just request cadence. (evidence: recommendation_freshness_metrics, strategic_requests, trace_metrics.strategic_llm)
3. Prioritize deliberate aim-plus-fire tests against current enemies; use short movement-plus-fire bursts, then compare score before/after and change direction/aim when progress stalls. Do not treat movement or pixel changes as demonstrated kills without score-linked evidence. (evidence: script_changes, score_progression, gameplay_outcome_metrics, executions)
4. Repair script validation and pending-step handling, and ensure requested durations are actually delivered or explicitly retried. This would reduce rejected patterns and the risk of counting unfinished actions as effective. (evidence: trace_metrics.script_execution, executions)
5. Increase OCR reliability/classification for score, lives, and game-over instructions; current failure-message detection is zero despite thousands of unclassified OCR regions. (evidence: gameplay_failure_metrics, representative_ocr_messages, gga-1:asteroid_capitalist:1696)

### blarglike

**Status:** complete

#### Gameplay

Score remained on Floor 1: raw 2, normalized 0.0011. Nutrients rose from 1 to 2, but the run never descended; repeated directional movement spent battery while score stayed flat. Reliable outcome classification is unavailable: 0/108 eligible executions assessed, despite resource and screenshot coverage. Avoid labeling individual moves effective/ineffective without verified result linkage.
Evidence: gga-1:blarglike:620, gga-1:blarglike:1988, gga-1:blarglike:1976

#### Recovery

Start and restart were both confirmed. Start averaged 2.39 s; restart averaged 9.64 s, so restart was notably slower. The first run depleted battery and was restarted; the second ended at battery 0. No evidence establishes why restart took longer.
Evidence: f5541ebd451841f09683ce891f9b6462, ee9feee568b34168aad979a19619ebac, gga-1:blarglike:1988

#### Execution

Physical input delivery was reliable (118/118 verified steps completed; no mismatches/failures), but execution quality was poor: long repeated cardinal-direction chunks and combined-key movement continued without a successful descent. A confirmed nutrient gain (+10) occurred during an up-left action; later an up action coincided with nutrient loss and score decrease, but the trace does not prove the key caused either change. Five primitive script validations were rejected; 8 of 49 proposed scripts registered.
Evidence: 0020ea8621bf4972b2297c9b110d39e2, 76784abe40224f8caa648b7f528dee02, 6f09966ed21e48f586fa2f2ef42abebe, f1fd6bc8d67143e0aa4df6b0f38fdf11

#### Strategic LLM

Recommendations understood the score formula and generally advised gathering nutrients, conserving battery, and reaching stairs. Contribution was limited: advice was generic, repeated, and not converted into a fresh, coherent route; actions followed stale screenshots and included repeated right/up/down/left sequences with no score gain. Fourteen responses arrived, one request was unanswered; 14/15 correlated executions were non-spatial and source-to-execution delay had a 39.67 s p95. Advice quality is therefore mixed, with its actual causal contribution uncertain.
Evidence: 2390ed1f14644981b97c14a4a31f9827, b4dee9a580ca4f849ba4801af99020ab, 1459308841bb46499eb0bb164849b49c, dccfdc17d666423085bf458c9c8271e6

#### OCR

OCR supplied useful HUD readings (battery, nutrients, floor/score) but also generated thousands of recognized regions, including fragments/noise; all 3006 messages awaited strategic classification. No failure message was detected, and no failure-message text was captured. Treat OCR text as uncertain unless corroborated by HUD/state metrics.
Evidence: gga-1:blarglike:1988, gga-1:blarglike:620

#### Memory

Retained memory usefully recorded the mechanics, score formula, and resource/stair locations. However, later findings repeated incorrect or stale battery/location estimates and continued recommending collection despite low battery; memory was not reliably updated into an actionable route. It is unknown which specific advice affected play.
Evidence: b4dee9a580ca4f849ba4801af99020ab, 2390ed1f14644981b97c14a4a31f9827, 8bb8ef890acc4834b6d0b48cf2139784

#### Prioritized recommendations

1. Build and execute a verified short route: identify current position, target the nearest worthwhile nutrient/battery, then reach stairs before battery depletion. Replan after each small move using updated state; stop blind repeated-direction chunks. (evidence: gga-1:blarglike:620, gga-1:blarglike:1988, gga-1:blarglike:1976)
2. Enforce a battery-aware objective policy: prioritize battery pickups when needed, avoid wall-bumping/revisiting, and switch from nutrient collection to stairs when remaining battery cannot support the detour. (evidence: gga-1:blarglike:264, gga-1:blarglike:620, gga-1:blarglike:1988)
3. Reduce strategic latency and require freshness checks before executing a recommendation; discard stale spatial plans and issue concise target/action guidance rather than generic direction scripts. (evidence: 2390ed1f14644981b97c14a4a31f9827, 1459308841bb46499eb0bb164849b49c, dccfdc17d666423085bf458c9c8271e6)
4. Fix script validation/registration and add per-action outcome attribution before tuning action patterns; current coverage does not support dependable effective-versus-ineffective classifications. (evidence: move_down, move_left, move_right, move_up, restart_game)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized) after a 100 s run; no win or battle restart is recorded. The dominant gameplay failure was spending most actions on digging without securing Iron or constructing defenses. Screenshots show a narrow tunnel ending at an indestructible outer-block boundary, with mutants in the adjacent open area. Actions cannot be labeled effective/ineffective by deterministic outcome assessment because none were formally assessed; repeated error text and stable resource readings nevertheless indicate many attempts did not advance the intended plan.
Evidence: score_progression, game_context, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:912, gga-1:cavebots:1700, gga-1:cavebots:1920, gga-1:cavebots:1996

#### Recovery

No start or restart events were recorded, so start/restart effectiveness is unknown. This trace appears to remain in one active run; score advanced to 99 s, but the evidence does not establish whether PLAY was successfully opened through a tracked start event.
Evidence: start_restart_metrics, current_state_metrics, score_progression

#### Execution

Physical inputs were largely delivered (87 verified steps; no execution failures), so the primary issue is not tool execution. Early repeated clicks at fixed UI positions and long repeated digging sequences consumed time; 13 dig scripts were rejected at validation, and many executed dig attempts were followed by 'can't dig here' / 'Unreachable block' OCR. The eastward digging sequence and repeats at nearly identical coordinates continued despite boundary warnings. Some resource/energy changes correlate with actions, but causality is not established; energy also passively regenerates. Outcome assessment coverage is zero, so effective versus ineffective patterns remain unconfirmed.
Evidence: script_execution, step_status_counts, input_activity, gga-1:cavebots:96, gga-1:cavebots:356, gga-1:cavebots:912, gga-1:cavebots:1700, objective_indicator_metrics, gameplay_outcome_metrics

#### Strategic LLM

12 requests yielded 11 responses, with one unanswered; mean response latency was 7.5 s. Recommendations were often directionally sensible (avoid indestructible boundary, use right-click movement, pursue resources/build defenses), but contribution was poor or uncertain: the advice repeatedly contradicted itself about digging east through the boundary versus digging inward, lacked fresh spatial grounding, and actions were delayed 17.9 s median after response; 52/54 correlated executions were marked spatially stale. Repeated templates continued after visible failure evidence, and no recommendation is formally linked to a scored improvement.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics, strategic_memory, gga-1:cavebots:912, gga-1:cavebots:1232

#### OCR

OCR reliably surfaced important cues including 'can't dig here', 'Unreachable block', and 'Outer block (indestructible)', as well as 'RMB to move here', 'A flagman that can dig', and resource counts. However, 1,372 recognized regions were all awaiting strategic assessment (none classified), and noisy fragments plus repeated OCR of the same screen may have obscured prioritization. Failure metrics report zero detected messages despite repeated OCR-confirmed errors.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:420, gga-1:cavebots:912, gga-1:cavebots:1444, gga-1:cavebots:1920

#### Memory

Strategic memory retained useful mechanics and objective facts: left-click digs, right-click moves the Core, boundary blocks are indestructible, Energy passively rises, and surviving/building defenses matters. It did not reliably retain or apply the decisive lesson: stop repeating boundary clicks after explicit failure and refresh spatial context before acting. Later memory reverted to recommending digging through the tan boundary; persistent transferable memory beyond this run is not evidenced.
Evidence: strategic_memory, gga-1:cavebots:420, gga-1:cavebots:516, gga-1:cavebots:912, gga-1:cavebots:1316, gga-1:cavebots:1700

#### Prioritized recommendations

1. Implement a hard feedback loop for digging: after an 'Outer block'/'can't dig' cue or repeated no-progress action, stop the sequence, refresh the screenshot/state, and choose a new adjacent diggable tile rather than replaying coordinates. (evidence: gga-1:cavebots:912, gga-1:cavebots:1700, gga-1:cavebots:1920, input_activity, recommendation_freshness_metrics)
2. Replace the open-ended digging plan with an early resource-to-defense build order: locate/collect Iron and Stone, then use contextual Q/W/E/R build controls for generators/turrets/bot factories; verify each build before continuing. Exact costs and best ordering are unknown from this trace. (evidence: game_context, gga-1:cavebots:1676, gga-1:cavebots:1996, strategic_memory)
3. Shorten strategic action batches and require current spatial evidence before each batch. The long response-to-execution lag and stale coordinates made otherwise plausible guidance unsafe to follow. (evidence: recommendation_freshness_metrics, strategic_llm, input_activity)
4. Improve assessment instrumentation/classification so OCR failure cues and before/after state are mapped to action outcomes; avoid treating pixel change alone as proof of progress. (evidence: gameplay_outcome_metrics, gameplay_failure_metrics, objective_indicator_metrics)
5. Correct strategic memory consistency: preserve the boundary warning as a high-confidence constraint and avoid conflicting directions to dig east through an indestructible wall. (evidence: strategic_memory, gga-1:cavebots:912, gga-1:cavebots:1316)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0679; final run score 5, high score 53). The play pattern repeatedly leaves the green line or fails to sustain line time: scores remain flat or fall to low values across long intervals, with only brief strong runs reaching 20, 32, and 53. Repeated short key holds and mixed-direction inputs appear poorly calibrated, but individual action effects cannot be attributed confidently because per-action outcomes were not assessed and score/health changes were not correlated.
Evidence: gga-1:off_line:4, gga-1:off_line:568, gga-1:off_line:728, gga-1:off_line:1192, gga-1:off_line:1292, gga-1:off_line:1460, gga-1:off_line:1992, health-step-121, health-step-161, health-step-251, health-step-341, health-step-421

#### Recovery

One start and 12 confirmed restarts; the initial start averaged 0.80 s, while confirmed restarts averaged 3.59 s. Recovery is inconsistent and often slow (range 1.10–7.24 s), and one final restart remained unconfirmed. Screens show the start prompt at 59.6 s and 99.6 s with restart opportunities nearby; repeated Space attempts are observable, but individual restart latency cannot be causally assigned to them.
Evidence: gga-1:off_line:1192, gga-1:off_line:1992, 0bface30012a4bf5b556e04308e51c60, f9a62648293140caa8fd0ac281df646f

#### Execution

No script validation or execution failures; 190 steps completed, with one pending execution and 456 confirmed input observations overall. The controller issued many 200 ms single- or paired-arrow actions, often repeated in batches; idle batches also occurred. Score rises coincide with some active periods and stalls/resets with others, but action-level effectiveness is unproven: outcome assessment is 0/118 eligible executions, with no score/health/resource attribution. Idle is especially questionable given the active-state no-input intervals, but its effect is uncertain.
Evidence: gga-1:off_line:1992, 173a890ca5854cacbfdca19203be4458, d424c132cb0a45baa58425f9ce9330e3, 17fe2a4b3bd54b589ba725b58b338998, gameplay_outcome_metrics

#### Strategic LLM

15 strategic requests yielded 9 responses, with no recorded failures, timeouts, invalid responses, or findings. No strategic requests, recommendation-to-execution correlations, or strategic memory entries were supplied, so recommendation quality and contribution to score are unknown; latency averaged 1.70 s for the responses.
Evidence: strategic_llm, recommendation_freshness_metrics

#### OCR

The key instructions are clearly legible in the supplied opening screenshot and repeated OCR: stay on the green line, avoid orange squares, collect blue healing squares, use arrow keys, and score is time spent on the line. No failure messages were detected. OCR repeats static instruction text throughout, so it does not by itself provide useful per-action feedback; the ending screen confirms score 5 versus high score 53.
Evidence: gga-1:off_line:4, gga-1:off_line:1992, gameplay_failure_metrics

#### Memory

No strategic memory was supplied. Thus there is no evidence of retained or reused gameplay knowledge; whether memory existed outside the supplied evidence is unknown.
Evidence: strategic_memory

#### Prioritized recommendations

1. Replace repeated unverified key batches with a visual feedback loop: estimate player position relative to the green line after each short steering pulse, then correct direction and stop correcting once aligned. Test whether this improves sustained score; pixel shifts alone do not establish success. (evidence: gga-1:off_line:568, gga-1:off_line:728, gga-1:off_line:1460, gameplay_outcome_metrics)
2. Treat the line as the primary objective and avoid exploratory/off-line movement; pursue blue squares only when a safe route is visually supported, and keep clear of orange squares. This follows explicit game instructions; their actual contact/health effects in this run are not independently measured. (evidence: gga-1:off_line:4, gga-1:off_line:568)
3. On a confirmed game-over/start screen, issue one Space press and verify the active screen promptly before retrying; reduce restart latency and avoid redundant start inputs. Preserve the useful high score across attempts by optimizing survival rather than restarting rapidly without a changed strategy. (evidence: gga-1:off_line:1192, gga-1:off_line:1992, start_restart_metrics)
4. Instrument and retain per-action outcomes (score, health, player position, before/after screenshots) and correlate them to recommendations and executed inputs. This is necessary to distinguish effective steering patterns from coincidence and to build reusable memory. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, recommendation_freshness_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome attribution is effectively absent: eligible executions were assessed at 0% in Asteroid Capitalist, Blarglike, CaveBots, and Off Line. This blocks reliable action tuning; zero detected failure messages despite many OCR regions awaiting classification compounds the blind spot (gameplay_outcome_metrics; gameplay_failure_metrics).
- Strategic feedback is too slow or stale for spatial play. Median source-to-execution delays were 15.5s in Asteroid Capitalist and 24.0s in CaveBots, with stale spatial information on 12/16 and 52/54 correlated actions respectively; Blarglike p95 reached 39.7s (recommendation_freshness_metrics).
- The harness spends effort on noisy, unclassified OCR and broad screenshot sampling without consistently extracting actionable state. Across games, hundreds to thousands of regions await classification; route-critical errors in CaveBots were not surfaced as detected failures (gameplay_failure_metrics; representative_ocr_messages).
- Script validation is inconsistent across games: 9 rejected scripts in Asteroid Capitalist, 5 in Blarglike, 13 in CaveBots, but none in Off Line. Physical input delivery itself was generally reliable, so validation and feedback—not basic input transport—are the common harness priorities (script_execution_counts).

### Game-specific problems

- Asteroid Capitalist: score peaked at $500, plateaued, then reset to $0 at 88.2s; cause is unknown. A confirmed restart followed, but repeated Play clicks preceded the transition and did not preserve the peak. Final score was $60 / 0.0868 normalized; action-level outcome assessment was absent (score_progression; start_restart_metrics; gameplay_outcome_metrics).
- Blarglike: remained on Floor 1 at score 2 / 0.0011 normalized while battery ended at 0. Directional movement and resource collection did not produce descent; restart was confirmed but slow (9.64s). The main issue is failure to convert movement into a battery-feasible route to stairs, not input delivery (score_progression; gga-1:blarglike:1988; start_restart_metrics).
- CaveBots: score 99 / 0.165 normalized reflects elapsed survival, not demonstrated objective progress. The run repeatedly dug toward an indestructible boundary without securing resources or defenses; OCR explicitly surfaced digging errors, yet the plan continued. Energy reached 27, but no Iron was recorded in the latest state (score_progression; gga-1:cavebots:912; gga-1:cavebots:1996).
- Off Line: highest of the four final normalized scores (0.0679), but final run score was 5 versus high score 53, with 12 confirmed restarts and one unconfirmed final restart. Repeated short/mixed-direction inputs did not sustain time on the line; mechanics are clear, but steering effects are unmeasured (score_progression; gga-1:off_line:4; start_restart_metrics).

### Transferable gameplay knowledge

- Use explicit game instructions as trusted mechanics, but keep mechanics separate from unverified spatial hypotheses: Asteroid uses aim/fire plus movement; Blarglike scores by floor progression with nutrients/battery and stairs; CaveBots requires resource collection and defense construction; Off Line rewards time on the green line while avoiding orange hazards and collecting blue healing (representative_ocr_messages; game_context; gga-1:off_line:4).
- For dynamic spatial tasks, make plans conditional on the latest view and measured state. Invalidate target coordinates after scene changes, boundary/error cues, resource changes, or long delays; do not replay cached actions simply because input execution succeeded (recommendation_freshness_metrics; gga-1:cavebots:912; gga-1:blarglike:1988).
- Use short action probes followed by score/resource/state checks. These runs establish reliable physical delivery but not causal action effectiveness; pixel change or coincident score/resource changes alone are insufficient evidence (script_execution_counts; gameplay_outcome_metrics).
- Preserve verified HUD/mechanics knowledge, but do not promote uncertain OCR or inferred enemy/player positions into persistent memory without fresh confirmation (strategic_memory; representative_ocr_messages).

### Script consolidation decisions

- Replace directional-name variants and coordinate-specific duplicates with parameterized primitives: move(direction, duration), aim_fire(target, duration), dig(target_tile, duration), and click/restart(input). Keep game-specific wrappers only where controls or objectives differ (script_changes).
- Retire or quarantine rejected scripts until validation is corrected; do not proliferate near-duplicate scripts to work around validation failures. Asteroid should consolidate its aim/fire and fly/move-fire variants; Blarglike should use one cardinal/diagonal movement primitive; CaveBots should parameterize dig and core-move targets (script_execution_counts; script_changes).
- Keep Off Line’s reliable short arrow-key inputs as the execution baseline, but add state-aware steering rather than expanding its script catalog (script_execution_counts; gga-1:off_line:4).
- Separate recovery controls from gameplay primitives and require confirmed menu/game-over state before start/restart actions. Avoid repeated Play/Space/R presses without state verification (start_restart_metrics; executions).

### Prioritized recommendations

- P1 — Instrument per-action outcomes first: correlate each verified action with before/after score, health/resources, objective indicators, and current screenshot/state; classify OCR failure cues. Without this, all four games have 0% eligible action assessment and strategy changes cannot be evaluated (gameplay_outcome_metrics; gameplay_failure_metrics).
- P2 — Reduce decision-to-action lag and enforce freshness gates. Re-observe immediately before spatial execution, discard stale recommendations, and limit batches to short actions with a checkpoint; this directly addresses the stale-location pattern in Asteroid Capitalist and CaveBots and long Blarglike delays (recommendation_freshness_metrics).
- P3 — Apply game-specific objective controllers: Asteroid Capitalist should verify active/game-over state and preserve/recover from the score reset; Blarglike should route to stairs under a battery budget; CaveBots should stop after boundary/no-dig feedback and switch to a verified resource-to-defense build order; Off Line should steer toward the line with incremental visual corrections (score_progression; gga-1:blarglike:1988; gga-1:cavebots:912; gga-1:off_line:4).
- P4 — Repair script validation and consolidate primitives before adding more scripts. Preserve reliable physical execution, but ensure requested durations and states are honored and reject duplicate or unverified patterns (script_execution_counts; script_changes).
- P5 — Improve state-focused OCR and memory hygiene: prioritize score, life/battery/energy, floor, line position, and explicit error/menu cues; suppress repeated static instruction text and require confidence/source freshness before carrying spatial claims forward (gameplay_failure_metrics; representative_ocr_messages; strategic_memory).

## Deterministic evidence and metrics

## asteroid_capitalist — v3317-20261223_025923-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2610; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2610.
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

- Average findings length: 79.2 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3317-20261223_025923-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 95 change(s) across Battery, Nutrients: 6 increased and 88 decreased; maximum values changed in 0 reading(s); 95 change(s) overlap verified script executions. Progress attribution: 0 passive, 89 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 3006; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3006.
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

- Average findings length: 87.1 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3317-20261223_025923-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 9 increased and 1 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1372; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1372.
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

- Average findings length: 96.5 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3317-20261223_025923-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1924; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1924.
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
| asteroid_capitalist | 6.32s | 2.19s | 4.26s | 2 | 0 |
| blarglike | 2.39s | 9.64s | 6.02s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 3.59s | 3.38s | 13 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 213 | 152 | 0 | 0 | 0 |
| blarglike | 242 | 123 | 370 | 0 | 0 |
| cavebots | 175 | 0 | 151 | 0 | 0 |
| off_line | 381 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/41 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/108 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/78 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/118 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 52/54 (96.3%) | 41/54 (75.9%) | 28/54 (51.9%) | 0/54 (0.0%) | 0/54 (0.0%) | 35/54 (64.8%) |
| blarglike | 118/119 (99.2%) | 108/119 (90.8%) | 61/119 (51.3%) | 0/119 (0.0%) | 102/119 (85.7%) | 60/119 (50.4%) |
| cavebots | 81/82 (98.8%) | 78/82 (95.1%) | 0/82 (0.0%) | 69/82 (84.1%) | 0/82 (0.0%) | 35/82 (42.7%) |
| off_line | 186/191 (97.4%) | 118/191 (61.8%) | 0/191 (0.0%) | 0/191 (0.0%) | 0/191 (0.0%) | 182/191 (95.3%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 41 | 0 | 0 | 0 | 0 | 0 | 0/41 |
| blarglike | 108 | 0 | 0 | 0 | 0 | 0 | 0/108 |
| cavebots | 78 | 0 | 0 | 0 | 0 | 0 | 0/78 |
| off_line | 118 | 0 | 0 | 0 | 0 | 0 | 0/118 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 16 | 7.00s / 8.00s | 8.70s / 16.71s | 15.50s / 24.71s | N/A |
| blarglike | 15 | 3.60s / 4.20s | 10.91s / 35.47s | 14.51s / 39.67s | N/A |
| cavebots | 54 | 6.20s / 7.40s | 17.94s / 27.40s | 23.97s / 33.87s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 12 | 3 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 52 | 2 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0279 | 0.0307 | 0.0307 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0036 | 0.0053 | 0.0053 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0332 | 0.1606 | 0.1606 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0025 | 213 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 9 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.1455 | 0.3011 | 0.4145 | 213 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0008 | 0.1402 | 0.1402 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 5.0000 | 213 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0027 | 0.0088 | 213 |
| asteroid_capitalist | Strategic request interval (P09) | 10.1168 | 13.2278 | 13.2278 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.6226 | 8.4554 | 8.4554 | 10 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.7055 | 8.4881 | 8.4881 | 10 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 128.4814 | 172.8992 | 509.9284 | 407 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.4856 | 157.3998 | 509.9284 | 213 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 143.1246 | 178.7592 | 194.5920 | 194 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `636561c2d5694728b1f697b5c1a128a7`: 13.228s vs 10.000s | N/A | N/A | P01=0.0257, P02=0.0021, P03=0.0299, P04=0.0004, P06=0.2109, P07=0.0003, P08=2.0000, P08_processing_duration=0.0006, P09=13.2278, P12=159.7771, P12_agent_process=108.6690, P12_ppocr_worker_process=159.7771 | 1 |
| asteroid_capitalist | Delayed `4a034338e6ef4cb3823720dd6b8fa2a7`: 10.174s vs 10.000s | N/A | N/A | P01=0.0282, P02=0.0041, P03=0.0327, P04=0.0002, P05=0.0000, P06=0.1845, P07=0.1402, P08=3.0000, P08_processing_duration=0.0005, P09=10.1735, P10=8.4554, P11=8.4881, P12=172.8992, P12_agent_process=137.5361, P12_ppocr_worker_process=172.8992 | 1 |
| asteroid_capitalist | Delayed `5108f5fdde85415e828e55f98dbbdfe4`: 10.161s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0036, P03=0.1606, P04=0.0002, P05=0.0000, P06=0.1016, P07=0.0004, P08=3.0000, P08_processing_duration=0.0005, P09=10.1615, P10=7.3671, P11=7.5276, P12=158.4689, P12_agent_process=136.4572, P12_ppocr_worker_process=158.4689 | 1 |
| asteroid_capitalist | Delayed `dc0a083a203448bcb2525352010f840f`: 10.134s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0036, P03=0.1325, P04=0.0002, P05=0.0001, P06=0.1077, P07=0.0008, P08=2.0000, P08_processing_duration=0.0005, P09=10.1340, P10=7.5278, P11=7.6603, P12=178.9629, P12_agent_process=101.1083, P12_ppocr_worker_process=178.9629 | 1 |
| asteroid_capitalist | Delayed `6ee8c6bf4f0b49518144057dffc9534e`: 10.126s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0034, P03=0.1227, P04=0.0003, P05=0.0000, P06=0.1076, P07=0.0017, P08=4.0000, P08_processing_duration=0.0007, P09=10.1258, P10=7.8022, P11=7.9249, P12=142.0489, P12_agent_process=101.2988, P12_ppocr_worker_process=142.0489 | 1 |
| asteroid_capitalist | Delayed `b7a216d9be0b42328bcbc11a0f863bed`: 10.108s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0053, P03=0.0349, P04=0.0002, P06=0.1402, P07=0.0720, P08=3.0000, P08_processing_duration=0.0008, P09=10.1077, P10=8.4356, P11=8.4705, P12=132.4540, P12_agent_process=102.0694, P12_ppocr_worker_process=132.4540 | 1 |
| asteroid_capitalist | Delayed `cdb47f58650d4021bf998dd7be6007ce`: 10.089s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0018, P03=0.1217, P04=0.0002, P05=0.0000, P06=0.1438, P07=0.0011, P08=1.0000, P08_processing_duration=0.0006, P09=10.0888, P10=6.4507, P11=6.5724, P12=167.1347, P12_agent_process=143.2175, P12_ppocr_worker_process=167.1347 | 1 |
| asteroid_capitalist | Delayed `b25b5391123e44109a0f91e13297b5ed`: 10.078s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0049, P03=0.0332, P04=0.0002, P05=0.0000, P06=0.1512, P07=0.0438, P08=3.0000, P08_processing_duration=0.0010, P09=10.0777, P10=7.7174, P11=7.7506, P12=181.3658, P12_agent_process=101.5931, P12_ppocr_worker_process=181.3658 | 1 |
| asteroid_capitalist | Delayed `06361d59191f434e967cb9f43e128055`: 10.034s vs 10.000s | N/A | N/A | P01=0.0250, P02=0.0026, P03=0.0278, P04=0.0004, P05=0.0001, P06=0.1101, P07=0.0006, P08=3.0000, P08_processing_duration=0.0006, P09=10.0335, P10=7.9572, P11=7.9851, P12=135.5145, P12_agent_process=99.4164, P12_ppocr_worker_process=135.5145 | 1 |
| asteroid_capitalist | Delayed `5b3ca97f870b4ec2af0849455c0af35b`: 10.032s vs 10.000s | N/A | N/A | P01=0.0254, P02=0.0042, P03=0.0299, P04=0.0002, P05=0.0000, P06=0.1585, P07=0.0004, P08=3.0000, P08_processing_duration=0.0003, P09=10.0319, P10=5.3110, P11=5.3409, P12=160.0214, P12_agent_process=101.7572, P12_ppocr_worker_process=160.0214 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0318 | 0.0346 | 0.0346 | 17 |
| blarglike | Strategic prompt construction (P02) | 0.0036 | 0.0060 | 0.0060 | 17 |
| blarglike | Scheduled to inference submission (P03) | 0.0362 | 0.5185 | 0.5185 | 17 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0009 | 0.0034 | 242 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.1447 | 0.8228 | 0.8792 | 242 |
| blarglike | Event loop scheduling delay (P07) | 0.0011 | 0.4989 | 0.4989 | 17 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 242 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0024 | 0.0053 | 242 |
| blarglike | Strategic request interval (P09) | 10.0381 | 10.5407 | 10.5407 | 16 |
| blarglike | Strategic inference duration (P10) | 7.4747 | 8.2097 | 8.2097 | 16 |
| blarglike | Total strategic request duration (P11) | 7.5971 | 8.7282 | 8.7282 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 135.6907 | 185.9140 | 244.8850 | 469 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 102.3481 | 159.2644 | 244.8850 | 242 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 153.2567 | 188.2119 | 206.3010 | 227 |
| blarglike | Delayed strategic requests | N/A | N/A | 14 | 14 |
| blarglike | Delayed `dccfdc17d666423085bf458c9c8271e6`: 10.541s vs 10.000s | N/A | N/A | P01=0.0346, P02=0.0060, P03=0.0410, P04=0.0003, P06=0.5133, P07=0.4989, P08=4.0000, P08_processing_duration=0.0016, P09=10.5407, P12=192.4871, P12_agent_process=100.2744, P12_ppocr_worker_process=192.4871 | 1 |
| blarglike | Delayed `e95ea8a5fdf24c6d801153e5b4ba4c3f`: 10.520s vs 10.000s | N/A | N/A | P01=0.0336, P02=0.0027, P03=0.5185, P04=0.0003, P05=0.0000, P06=0.4633, P07=0.0011, P08=2.0000, P08_processing_duration=0.0002, P09=10.5200, P10=8.2097, P11=8.7282, P12=145.5117, P12_agent_process=100.1218, P12_ppocr_worker_process=145.5117 | 1 |
| blarglike | Delayed `b78fc7b4ce3248b2abedcc9f58475919`: 10.507s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0036, P03=0.5051, P04=0.0003, P05=0.0000, P06=0.4873, P07=0.0012, P08=4.0000, P08_processing_duration=0.0014, P09=10.5067, P10=7.3707, P11=7.8758, P12=163.6439, P12_agent_process=100.4590, P12_ppocr_worker_process=163.6439 | 1 |
| blarglike | Delayed `8bb8ef890acc4834b6d0b48cf2139784`: 10.391s vs 10.000s | N/A | N/A | P01=0.0342, P02=0.0049, P03=0.0398, P04=0.0004, P05=0.0000, P06=0.4987, P07=0.3504, P08=2.0000, P08_processing_duration=0.0012, P09=10.3907, P10=7.6010, P11=7.6407, P12=155.7749, P12_agent_process=161.6875, P12_ppocr_worker_process=155.7749 | 1 |
| blarglike | Delayed `1459308841bb46499eb0bb164849b49c`: 10.316s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0043, P03=0.0389, P04=0.0003, P05=0.0000, P06=0.5014, P07=0.2764, P08=4.0000, P08_processing_duration=0.0016, P09=10.3157, P10=7.9558, P11=7.9946, P12=149.5731, P12_agent_process=109.4592, P12_ppocr_worker_process=149.5731 | 1 |
| blarglike | Delayed `2390ed1f14644981b97c14a4a31f9827`: 10.121s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0021, P03=0.0332, P04=0.0003, P05=0.0000, P06=0.2666, P07=0.0876, P08=2.0000, P08_processing_duration=0.0015, P09=10.1212, P10=6.2933, P11=6.3264, P12=147.0918, P12_agent_process=118.4740, P12_ppocr_worker_process=147.0918 | 1 |
| blarglike | Delayed `aa47f3bc5e3e41b9b69bdddfb9f7e7bc`: 10.039s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0043, P03=0.0377, P04=0.0003, P05=0.0000, P06=0.5017, P07=0.0009, P08=2.0000, P08_processing_duration=0.0010, P09=10.0390, P10=8.1171, P11=8.1548, P12=149.7300, P12_agent_process=100.1985, P12_ppocr_worker_process=149.7300 | 1 |
| blarglike | Delayed `cb457b29adfa4b168df716adaf225ab9`: 10.038s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0042, P03=0.0363, P04=0.0004, P05=0.0000, P06=0.0388, P07=0.0011, P08=2.0000, P08_processing_duration=0.0002, P09=10.0382, P10=7.8319, P11=7.8682, P12=159.9911, P12_agent_process=115.7222, P12_ppocr_worker_process=159.9911 | 1 |
| blarglike | Delayed `9957f48e4f5049ef846297e8a877dd74`: 10.038s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0040, P03=0.0362, P04=0.0003, P05=0.0000, P06=0.2222, P07=0.0013, P08=2.0000, P08_processing_duration=0.0002, P09=10.0380, P10=7.6141, P11=7.6504, P12=170.9949, P12_agent_process=100.9535, P12_ppocr_worker_process=170.9949 | 1 |
| blarglike | Delayed `a645ceb8ad7e461fb2d1fadee8ba367d`: 10.037s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0034, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.5116, P07=0.0013, P08=3.0000, P08_processing_duration=0.0005, P09=10.0372, P10=7.4310, P11=7.4664, P12=144.2973, P12_agent_process=100.1822, P12_ppocr_worker_process=144.2973 | 1 |
| blarglike | Delayed `823a9b70efee4c0cad07aca353a0a21e`: 10.037s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0040, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.5006, P07=0.0015, P08=4.0000, P08_processing_duration=0.0015, P09=10.0369, P10=7.5184, P11=7.5535, P12=162.2150, P12_agent_process=109.6022, P12_ppocr_worker_process=162.2150 | 1 |
| blarglike | Delayed `0d65c4a81188439dbeab2848fa6cd953`: 10.036s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0037, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.4977, P07=0.0008, P08=2.0000, P08_processing_duration=0.0001, P09=10.0362, P10=7.6201, P11=7.6550, P12=161.8970, P12_agent_process=100.0983, P12_ppocr_worker_process=161.8970 | 1 |
| blarglike | Delayed `497b2dae3cff42a4a5f56c013d1f1472`: 10.036s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0031, P03=0.0346, P04=0.0004, P06=0.0417, P07=0.0003, P08=2.0000, P08_processing_duration=0.0017, P09=10.0361, P10=6.1044, P11=6.1390, P12=167.8765, P12_agent_process=114.7915, P12_ppocr_worker_process=167.8765 | 1 |
| blarglike | Delayed `b4dee9a580ca4f849ba4801af99020ab`: 10.002s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0023, P03=0.0340, P04=0.0003, P05=0.0000, P06=0.0375, P07=0.0009, P08=2.0000, P08_processing_duration=0.0011, P09=10.0015, P10=6.3258, P11=6.3599, P12=178.8014, P12_agent_process=104.9123, P12_ppocr_worker_process=178.8014 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0293 | 0.0336 | 0.0336 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0044 | 0.0071 | 0.0071 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0353 | 0.0390 | 0.0390 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0021 | 0.0062 | 175 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1962 | 0.8432 | 0.8780 | 175 |
| cavebots | Event loop scheduling delay (P07) | 0.1150 | 0.5126 | 0.5126 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 175 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0020 | 0.0048 | 175 |
| cavebots | Strategic request interval (P09) | 10.1475 | 10.5459 | 10.5459 | 11 |
| cavebots | Strategic inference duration (P10) | 7.4359 | 8.9246 | 8.9246 | 11 |
| cavebots | Total strategic request duration (P11) | 7.4708 | 8.9585 | 8.9585 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 141.8407 | 185.6021 | 277.3838 | 328 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.8141 | 188.0618 | 204.2739 | 175 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 155.6202 | 183.2770 | 277.3838 | 153 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `1581942c025e48aba5164fd3524e0289`: 10.546s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0031, P03=0.0322, P04=0.0004, P05=0.0000, P06=0.5158, P07=0.5126, P08=2.0000, P08_processing_duration=0.0005, P09=10.5459, P10=7.8307, P11=7.8629, P12=149.2369, P12_agent_process=130.1860, P12_ppocr_worker_process=149.2369 | 1 |
| cavebots | Delayed `e43aa68b260d4d228aa69cf81e8f58c8`: 10.533s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0044, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.5037, P07=0.4966, P08=1.0000, P08_processing_duration=0.0002, P09=10.5325, P10=7.8607, P11=7.8958, P12=178.6169, P12_agent_process=103.5658, P12_ppocr_worker_process=178.6169 | 1 |
| cavebots | Delayed `7c35c1492e454c41bf5a04d20dbadaaa`: 10.393s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0053, P03=0.0390, P04=0.0003, P06=0.5325, P07=0.3528, P08=3.0000, P08_processing_duration=0.0005, P09=10.3930, P12=150.8526, P12_agent_process=121.7445, P12_ppocr_worker_process=150.8526 | 1 |
| cavebots | Delayed `ef2dc2cfd793421e837fb030f6ed83db`: 10.367s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0039, P03=0.0340, P04=0.0002, P05=0.0000, P06=0.5201, P07=0.3320, P08=3.0000, P08_processing_duration=0.0005, P09=10.3666, P10=7.6565, P11=7.6905, P12=173.9975, P12_agent_process=113.2405, P12_ppocr_worker_process=173.9975 | 1 |
| cavebots | Delayed `160ba00ed1f145e19879fb1d8afc11a3`: 10.285s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0043, P03=0.0368, P04=0.0003, P05=0.0000, P06=0.4853, P07=0.2474, P08=2.0000, P08_processing_duration=0.0005, P09=10.2848, P10=7.0279, P11=7.0646, P12=167.7454, P12_agent_process=176.4572, P12_ppocr_worker_process=167.7454 | 1 |
| cavebots | Delayed `60d079bc56674f31b858e9f1087aefee`: 10.148s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0040, P03=0.0307, P04=0.0008, P05=0.0000, P06=0.3002, P07=0.1162, P08=2.0000, P08_processing_duration=0.0015, P09=10.1475, P10=7.0051, P11=7.0359, P12=277.3838, P12_agent_process=98.5961, P12_ppocr_worker_process=277.3838 | 1 |
| cavebots | Delayed `a17a3d64e3264e3aae820917d1a8fd85`: 10.147s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0037, P03=0.0363, P04=0.0003, P05=0.0000, P06=0.5156, P07=0.1104, P08=1.0000, P08_processing_duration=0.0008, P09=10.1474, P10=7.9785, P11=8.0148, P12=225.2360, P12_agent_process=104.1201, P12_ppocr_worker_process=225.2360 | 1 |
| cavebots | Delayed `44f79bde55cf466c81f24a4a886a709b`: 10.038s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0071, P03=0.0363, P04=0.0009, P05=0.0000, P06=0.1194, P07=0.0008, P08=1.0000, P08_processing_duration=0.0007, P09=10.0376, P10=7.3580, P11=7.3943, P12=171.1574, P12_agent_process=134.9382, P12_ppocr_worker_process=171.1574 | 1 |
| cavebots | Delayed `0be1290ebb4d4fa989f07ff237c1682e`: 10.037s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0057, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.1574, P07=0.0004, P08=1.0000, P08_processing_duration=0.0005, P09=10.0372, P10=7.1016, P11=7.1371, P12=165.1215, P12_agent_process=139.8426, P12_ppocr_worker_process=165.1215 | 1 |
| cavebots | Delayed `7ac6fc4c1bfd49a6a18da8c09c453a33`: 10.037s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0058, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.5072, P07=0.0013, P08=1.0000, P08_processing_duration=0.0004, P09=10.0369, P10=7.4359, P11=7.4708, P12=159.4628, P12_agent_process=102.8987, P12_ppocr_worker_process=159.4628 | 1 |
| cavebots | Delayed `871bd2bdd8f1431ebf3146af060fce73`: 10.035s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0068, P03=0.0339, P04=0.0003, P05=0.0001, P06=0.5171, P07=0.0008, P08=3.0000, P08_processing_duration=0.0007, P09=10.0351, P10=8.9246, P11=8.9585, P12=164.7368, P12_agent_process=122.7923, P12_ppocr_worker_process=164.7368 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0004 | 0.0006 | 0.0006 | 15 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0017 | 0.0017 | 15 |
| off_line | Scheduled to inference submission (P03) | 0.0009 | 0.0021 | 0.0021 | 15 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0007 | 381 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 9 |
| off_line | Gameplay callback duration (P06) | 0.0966 | 0.1799 | 0.2518 | 381 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0015 | 0.0015 | 15 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 381 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0008 | 0.0034 | 381 |
| off_line | Strategic request interval (P09) | 7.5880 | 10.0111 | 10.0111 | 14 |
| off_line | Strategic inference duration (P10) | 2.0837 | 3.6314 | 3.6314 | 15 |
| off_line | Total strategic request duration (P11) | 2.0847 | 3.6335 | 3.6335 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 128.7679 | 217.9919 | 273.5874 | 744 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.4943 | 134.6243 | 165.2112 | 381 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 165.6436 | 233.3888 | 273.5874 | 363 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `30f7d1d3c0a3428fa7f2c208a711d452`: 10.011s vs 10.000s | N/A | N/A | P01=0.0006, P02=0.0002, P03=0.0012, P04=0.0000, P06=0.0696, P07=0.0000, P08=2.0000, P08_processing_duration=0.0003, P09=10.0111, P10=2.2185, P11=2.2197, P12=137.8012, P12_agent_process=101.3521, P12_ppocr_worker_process=137.8012 | 1 |
| off_line | Delayed `3787b97b346e44ab963ae4ea7f5faf7b`: 10.001s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0017, P03=0.0021, P04=0.0002, P06=0.0862, P07=0.0015, P08=1.0000, P08_processing_duration=0.0006, P09=10.0011, P10=3.6314, P11=3.6335, P12=168.7526, P12_agent_process=101.1570, P12_ppocr_worker_process=168.7526 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2610 | 0 | 2610 | 0 |
| blarglike | 3006 | 0 | 3006 | 0 |
| cavebots | 1372 | 0 | 1372 | 0 |
| off_line | 1924 | 0 | 1924 | 0 |
