# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

The run earned 340 by 52.6 s, then stayed flat through 67.6 s; the trace’s final displayed score resets to 0 at 69 s while normalized score remains 0.059. Screenshots show the ship amid dense enemy formations, with lives visibly falling from eight at 17 s to one at 57 s; by 97.6 s the game appears active again with five lives and score 0. Exact causes of the score reset and renewed state are uncertain. Evidence does not support labeling individual actions effective or ineffective: outcome assessment is 0/153 and per-execution score/health deltas are absent. Shooting appears associated with score gains at run level, but action-level causality is unverified.
Evidence: gga-1:asteroid_capitalist:340, gga-1:asteroid_capitalist:504, gga-1:asteroid_capitalist:660, gga-1:asteroid_capitalist:820, gga-1:asteroid_capitalist:984, gga-1:asteroid_capitalist:1144, gga-1:asteroid_capitalist:1952

#### Recovery

The start click was physically completed at about 1.2 s, but the start metrics mark it unconfirmed; no confirmed restart is recorded. A Play click at 77.7–78.6 s completed physically, but no resulting state is captured in its supporting observation, so restart effectiveness is uncertain. The later screenshot is not enough to prove that click caused the apparent active state.
Evidence: ce46dd2563ff4f7cb355c71f4ba19405, 18bcbd685b4e4f18b89ed498af33ceaa, gga-1:asteroid_capitalist:1952

#### Execution

153/153 counted steps completed and were physically confirmed; no validation or execution failures. Actions mixed movement keys with firing, varied mouse aim, and included repeated short firing bursts and many clicks. Score advanced during the run, but the trace provides no execution-correlated score/health/resource changes or assessed action outcomes, so specific effective and ineffective patterns cannot be identified. Long no-input intervals at 1.4–2.8 s and 69.4–100 s require visual review; the latter overlaps the score reset and possible recovery.
Evidence: 0218be17c2f3460a926b8aa29e5ac61a, 18bcbd685b4e4f18b89ed498af33ceaa

#### Strategic LLM

12 requests produced 11 responses and one unanswered request; no failures, timeouts, invalid responses, or findings were recorded. Mean response latency was 4.33 s (p95 4.80 s). No strategic requests or recommendation-to-execution correlations are supplied, so recommendation quality and contribution to score are unknown.

#### OCR

No OCR regions, recognized messages, or classified failure messages were recorded. No significant instruction/failure message can be reported beyond the supplied game controls: WASD/arrows to fly, mouse to aim, hold left mouse to fire, and click Play after losing the last life. Whether any failure message appeared is unknown.
Evidence: gga-1:asteroid_capitalist:4

#### Memory

No strategic memory entries were supplied, so usefulness or retention cannot be assessed.

#### Prioritized recommendations

1. Add outcome instrumentation and inspect before/after evidence around the 67.6–69 s score reset and the long 69.4–100 s interval; distinguish game-over, restart, and score-reset states before acting. (evidence: gga-1:asteroid_capitalist:984, gga-1:asteroid_capitalist:1144, gga-1:asteroid_capitalist:1952)
2. Once targets are observable, aim/fire in sustained, target-directed intervals while using movement to avoid incoming threats; verify score and lives after each interval rather than treating firing bursts as proven wins. (evidence: gga-1:asteroid_capitalist:340, gga-1:asteroid_capitalist:820, gga-1:asteroid_capitalist:1144)
3. Confirm the result of both start and restart clicks with a follow-up state check; do not leave the run idle for the remaining episode if the game is still playable. (evidence: ce46dd2563ff4f7cb355c71f4ba19405, 18bcbd685b4e4f18b89ed498af33ceaa)
4. Reduce strategic latency or use a fast fallback for time-sensitive combat decisions; one of 12 requests was unanswered and responses averaged over four seconds. (evidence: none)

### blarglike

**Status:** complete

#### Gameplay

Run score stayed at 1 on Floor 1; no descent or nutrient gain is evidenced. Movement spent battery while the player remained in the same general starting region. Outcome classification is unavailable (0/50 executions assessed), so specific moves cannot reliably be called effective or ineffective. Repeated long directional sequences and combined-direction inputs are risky in a one-step-per-press game, but the trace does not prove they caused the low score.
Evidence: score_progression, objective_indicator_metrics, gameplay_outcome_metrics, input_activity, gga-1:blarglike:104, gga-1:blarglike:676, gga-1:blarglike:1232, gga-1:blarglike:1756, gga-1:blarglike:1992

#### Recovery

Start and restart both completed: 12.65 s and 9.31 s respectively (10.98 s mean). Restart was confirmed, but the post-restart state shows Floor 1 with battery 47/50 and nutrients 1; there is no evidence restart improved strategy or score. Mission-success text is described in controls, but no OCR or failure-message record confirms it appeared in this run.
Evidence: start_restart_metrics, gga-1:blarglike:104, gga-1:blarglike:1756, gameplay_failure_metrics, current_state_metrics

#### Execution

Physical input reliability is high (61 completed verified steps; 49/50 eligible executions physically confirmed), with no execution failures. However, 9 script validations failed, and several repeated inputs occurred across extended windows. Some actions were grouped as simultaneous directional keys despite controls specifying arrow-key steps; their in-game result is uncertain. Battery changed 49 times (46 negative, 3 positive), with 40 changes action-associated; do not attribute all movement or score outcomes to individual pixel changes.
Evidence: script_execution, objective_indicator_metrics, input_activity, executions

#### Strategic LLM

17 strategic requests produced 15 responses (no failures/timeouts; one unanswered), averaging 6.99 s with p95 8.56 s. Advice correctly recognized the score formula, battery cost, and value of flowers/stairs, but was often generic, contradictory, or insufficiently grounded in current position: it repeatedly suggested collecting batteries then flowers then stairs, while no descent or nutrient increase is recorded. Several later requests used unavailable source screenshots or stale-looking state descriptions; recommendation-to-execution correlation metrics are absent, so causal contribution cannot be established.
Evidence: strategic_llm, strategic_performance_metrics, strategic_requests, strategic_memory, recommendation_freshness_metrics, score_progression

#### OCR

No OCR-recognized failure messages or text regions were recorded. A strategic finding quotes a partial “Ooooh!” message, but it is not independently OCR-confirmed; whether it was an instruction, failure notice, or meaningful event remains uncertain. No target-coordinate failure messages were captured.
Evidence: gameplay_failure_metrics, current_state_metrics, strategic_memory

#### Memory

Retained useful mechanics: score = floor × nutrients, battery decreases per move, flowers provide nutrients, batteries replenish power, and stairs descend. Memory did not reliably retain accurate live state: one later finding describes a fresh start and battery 49/50 despite the same episode having earlier reached critically low battery and score 1. It is uncertain whether this reflects a restart or stale/inconsistent visual interpretation; memory should distinguish verified state from hypotheses.
Evidence: strategic_memory, score_progression, objective_indicator_metrics, gga-1:blarglike:1232, gga-1:blarglike:1756

#### Prioritized recommendations

1. Replace exploratory directional sweeps with a verified, short path plan: inspect the current board, route to reachable nutrients and/or a battery, then take stairs; after each one-step input, re-read battery, nutrients, floor, and player location before continuing. (evidence: game_context, score_progression, objective_indicator_metrics, input_activity, gga-1:blarglike:104, gga-1:blarglike:676)
2. Stop repeated moves when the expected state change is absent; avoid simultaneous arrow keys and avoid wall-bumping because every move consumes battery. Prefer isolated single-direction steps with a visual/state check between them. (evidence: game_context, input_activity, script_execution, objective_indicator_metrics)
3. Make strategic advice state-specific and freshness-gated: use the latest available screenshot/state, verify any proposed target is reachable, and avoid continuing a plan when source screenshots are unavailable or battery has materially changed. (evidence: strategic_requests, strategic_memory, recommendation_freshness_metrics, strategic_performance_metrics)
4. Improve trace assessment coverage by correlating executions with before/after screenshots and explicit score/resource changes; retain uncertainty rather than labeling actions effective based only on pixel difference. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, executions)
5. Reduce start/restart delay where possible, but prioritize route efficiency over this secondary gain; both transitions were confirmed, and the larger score limitation was the lack of evidenced nutrient/floor progress. (evidence: start_restart_metrics, score_progression)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 seconds (0.165 normalized), far short of the 600-second win condition. The run spent most of its time repeatedly probing dig targets around the Core; it produced only Stone 1 by the final screenshot, with Iron still 0, and no observed generator/factory build or mutant-base destruction. Trace-based outcome classification is absent, so individual actions cannot be confidently labeled effective or ineffective from pixel changes alone. A limited positive signal: the final screenshot shows the Core displaced leftward and Stone 1, but the trace does not establish which action caused either change.
Evidence: gga-1:cavebots:1988, gga-1:cavebots:1708, gga-1:cavebots:4, gga-1:cavebots:1156, gga-1:cavebots:1420

#### Recovery

No starts or restarts were counted or confirmed (start_count=0, restart_count=0); the trace therefore does not support an effectiveness estimate. A PLAY click was physically completed around 64 seconds, but no subsequent defeat/restart sequence is established. The run appears to have remained in setup/early battle rather than recovering into a new battle; uncertain whether PLAY actually opened battle.
Evidence: 261ef81fde3f4b0ba18036765e1f91b5, 358dd1876bf448188b1bf5c8f164f123

#### Execution

Most calls were physically completed, but 6 scripts were validation-rejected and 1 step remained unverified; no execution failures were counted. Repeated target patterns were costly: digging east at fixed coordinates continued despite the visible indestructible outer block, while repeated digging below/around the Core yielded no tracked Iron and only one Stone by the end. One early selected click was at a distant screen position; many repeated clicks were not grounded in an updated verified state. Deterministic metrics show 91 completed steps and 222 confirmed input observations, but outcome assessment covered 0/73 eligible executions, so action efficacy remains largely unknown.
Evidence: dig_above_core, dig_down, dig_right, dig_right_of_core, dig_up, move_core_right, gga-1:cavebots:1988, gga-1:cavebots:1708

#### Strategic LLM

Strategic reasoning identified useful controls and the need to obtain resources/build defenses, but recommendations were inconsistent and poorly grounded in current state. It alternated between westward digging, eastward digging, moving the Core, and then correctly noting the east boundary was indestructible—yet later again recommended digging east. Several recommendations were stale by execution: source-to-response delays were roughly 6–8 seconds, and recommendation execution correlation was 0. Requests had mean latency 7.30 seconds (p95 9.77), with 1 unanswered of 12. No recommendation-to-score contribution can be confirmed.
Evidence: bde7d8c5e87448bbba49a9e7acf0ddce, 527b2a95f9af44c3b40aa45a2d840a30, 7175a2e09a584fd6bde4f7e72a0793aa, 8a85731df50e4c24880d48b352390844

#### OCR

Screenshots and strategic findings expose important messages: “Unreachable block,” “Error: can’t dig here,” and “Outer block (indestructible).” These should have stopped repeated east-boundary attempts. The hover hint “Cave area >> RMB to move here” indicates a way to move the Core, but its use is not shown to improve survival. OCR metrics report no recognized failure messages, so these are screenshot/findings evidence rather than counted OCR detections.
Evidence: gga-1:cavebots:324, gga-1:cavebots:1156, gga-1:cavebots:1988, gga-1:cavebots:540

#### Memory

Strategic memory retained several useful facts: left-click digging needs adjacent open ground, the boundary is indestructible, RMB can move the Core, and construction requires resources. Retention did not reliably translate into behavior: later findings again suggested digging east despite the recorded boundary warning, and repeated actions targeted similar positions without verified resource progress. Useful procedural memory should be compact, state-linked, and updated from confirmed outcomes; current evidence cannot establish what persisted beyond this run.
Evidence: bde7d8c5e87448bbba49a9e7acf0ddce, 527b2a95f9af44c3b40aa45a2d840a30, c7b6077e42614777b6d165845cb7d7a3, 8a85731df50e4c24880d48b352390844

#### Prioritized recommendations

1. Add an action-result gate: after each dig, verify target accessibility/resource change; on “can’t dig here,” “Unreachable block,” or indestructible tooltip, blacklist that tile/region and re-localize before another attempt. (evidence: gga-1:cavebots:324, gga-1:cavebots:1156, gga-1:cavebots:1988)
2. Replace fixed repeated coordinates with fresh screenshot-grounded target selection adjacent to confirmed open tunnel; require resource confirmation before continuing a dig sequence. This is the clearest path toward Iron/Stone needed for structures. (evidence: gga-1:cavebots:4, gga-1:cavebots:1988, gga-1:cavebots:1708)
3. Prioritize an explicit early economy/defense build plan (collect resources, build generator and turret, then factory) and verify each placement, rather than spending most of the run exploring without construction. (evidence: 358dd1876bf448188b1bf5c8f164f123, gga-1:cavebots:1988)
4. Reduce strategic latency and stale-plan reuse: request current-state advice, execute fewer actions per recommendation, and re-assess after each verified state change; track recommendation-to-execution and score contribution. (evidence: bde7d8c5e87448bbba49a9e7acf0ddce, strategic_performance_metrics, recommendation_freshness_metrics)
5. Instrument lifecycle confirmation and outcome coverage so PLAY/OK, defeat, restart, resource, and survival changes are verified; current start/restart and per-action outcome counts are zero despite extensive activity. (evidence: start_restart_metrics, gameplay_outcome_metrics, 261ef81fde3f4b0ba18036765e1f91b5)

### off_line

**Status:** complete

#### Gameplay

The run scored 61 at its best, then repeatedly reset to low scores; final score was 9 (normalized 0.0781). The player appears centered on the green line in supplied gameplay frames, but the score traces show repeated collapses, consistent with frequent deaths/restarts rather than sustained survival. Inputs were mostly short 200 ms steering actions interspersed with long idle stretches; action-level effectiveness cannot be established because no outcomes were assessed and score/health changes were not correlated to executions.
Evidence: gga-1:off_line:4, gga-1:off_line:356, gga-1:off_line:616, gga-1:off_line:1312, gga-1:off_line:1984, health-step-126, health-step-131, health-step-291, health-step-326

#### Recovery

One start and eight restart opportunities were recorded; nine of ten were confirmed. Initial start took 17.28 s, while restart averaged 3.11 s but varied substantially (0.18–8.54 s). Repeated restart cycles recovered some score, but the run ended at 9; one restart was still unconfirmed near the end. Evidence does not identify why recovery latency varied.
Evidence: ee9df77156c8453e97590728185320a1, 1d54714b927443a4853a06cd7127e0c5, 91a8aea83e8a4a5297b24692eea2fcc5, c5be2dd805774dc3a70879a83028d09f, a27c5db2e9fc4ae9ad4f6c1681d96f58, stop-final

#### Execution

Script validation and execution metrics are clean (zero validation or execution failures; 151 completed steps), so the main problem is not evidenced as command delivery failure. The observed strategy included repeated short steering bursts and 86 idle actions over 17.3–99.0 s; the long idle intervals require visual review, but cannot be called ineffective from action records alone. No action has a measured score, health, or resource outcome, so effective/ineffective action attribution remains unknown.
Evidence: step_status_counts, requested_executed_discrepancies, execution_id:0a36bcc71da14405b2f3f8d47dc736c8, execution_id:453b56f56dcc4340996bbb910cc0fc6c, execution_id:85dab7d2d4334c649c453b4660d0254d, measurement_coverage

#### Strategic LLM

Three valid responses (13 requests, 7 responses overall; one unanswered) gave broadly relevant advice to remain on the line, avoid orange hazards, and collect blue healing squares when safe. However, recommendations were weakly grounded: source screenshots were unavailable in correlated execution records, observations were stale/reused, and the advice repeatedly favored idle actions despite repeated score resets. Contribution to score is unproven; there were no correlated execution outcomes or recommendation freshness measurements.
Evidence: strategic_memory:93d8fff9610948d59175d5372944c49d, strategic_memory:e98e2c30c81f42b29e21c2207de8f8aa, strategic_memory:a7df71c4864d430dbfddf35e38f95428, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. Supplied title-screen text gives the key instructions: stay on the green line to preserve health, collect blue squares, avoid orange squares, and use arrow keys; Space starts and restarts. No explicit failure message or cause is available.
Evidence: ocr_recognized_messages, game_context, gga-1:off_line:4

#### Memory

Strategic memory retained the core mechanics and a sensible baseline strategy, but its state claims were unreliable or inconsistent: it alternately described score 4, 22, and 10 and player color/position inconsistently. It was reused across later recommendations without fresh screenshot evidence in the correlated execution records. Useful mechanics were retained; reliable, actionable state memory was not demonstrated.
Evidence: strategic_memory:93d8fff9610948d59175d5372944c49d, strategic_memory:e98e2c30c81f42b29e21c2207de8f8aa, strategic_memory:a7df71c4864d430dbfddf35e38f95428, gga-1:off_line:356, gga-1:off_line:1312

#### Prioritized recommendations

1. Replace prolonged idle/restart behavior with frequent state checks and short, feedback-driven steering: verify player alignment and health/score after each small adjustment, and react to nearby hazards before committing to longer waits. The trace shows long idle runs and repeated score collapses, although causality for any particular action is unverified. (evidence: repeated_action_candidates_requiring_visual_result_check, no_input_intervals_requiring_visual_state_check, health-step-126, health-step-291, gameplay_outcome_metrics)
2. Improve recovery handling: detect the title/death screen promptly, issue Space once, confirm play resumed, and avoid spending several seconds on repeated uncertain restart attempts. The initial start and some restarts were slow, with one restart unconfirmed at the end. (evidence: ee9df77156c8453e97590728185320a1, start_restart_metrics, a27c5db2e9fc4ae9ad4f6c1681d96f58)
3. Make strategic recommendations use a fresh, available screenshot and current score/state, and stop reusing stale idle advice after score resets. Validate each recommended action against subsequent score/health evidence before treating it as effective. (evidence: strategic_requests, strategic_memory:93d8fff9610948d59175d5372944c49d, strategic_memory:e98e2c30c81f42b29e21c2207de8f8aa, recommendation_freshness_metrics)
4. Add action-outcome instrumentation linking executions to score/health changes and before/after frames; the current run cannot distinguish useful steering from harmful steering or safe idle periods. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, measurement_coverage)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Across all four games, action-outcome coverage is 0% and score/resource snapshots are empty; this prevents reliable action-level learning or causal validation despite many physically confirmed inputs (e.g., `measurement_coverage`, `gameplay_outcome_metrics`).
- Screenshots were heavily omitted from assessment requests (8 retained per game, 168–307 omitted), while strategic recommendations lack execution correlations. Keep concise decision evidence, but ensure fresh frames and outcomes are available at decision points (`request_evidence`, `recommendation_freshness_metrics`).
- Strategic requests were often unanswered and materially slower than gameplay actions; observed means were 4.33–7.30 s, with one unanswered request per game (`strategic_request_counts`). Use fast local rules for immediate control and reserve strategic calls for planning. 

### Game-specific problems

- Asteroid Capitalist: normalized score reached only 0.059; score stopped improving by 52.6 s, then displayed score reset to zero around 69 s. The apparent later active state does not establish successful recovery. Low lives at 57 s and a long late idle interval make survival/recovery the central issue (`gga-1:asteroid_capitalist:820`, `:984`, `:1144`, `:1952`).
- Blarglike: score remained 1 on Floor 1, with no evidenced descent or nutrient gain; 9 scripts were rejected and movement consumed battery. Advice did not reliably turn known mechanics into a route (`score_progression`, `script_execution`, `objective_indicator_metrics`).
- Cavebots: score 99/600 seconds (0.165 normalized), with only Stone 1 and Iron 0 by the final screenshot; much of the run was spent probing dig positions rather than establishing economy/defense. Six scripts were rejected and one step unverified (`gga-1:cavebots:1988`, `:1708`, `script_execution`).
- Off Line: best score 61, final 9, with repeated collapses and eight restart opportunities. Execution was clean, but 86 idle actions and stale/reused advice left no demonstrated sustained survival (`score_progression`, `lifecycle_and_recovery`, `strategic_memory`).

### Transferable gameplay knowledge

- Use short action batches with a verify-before-repeat gate: observe the latest state, act, then confirm the objective/resource change. Stop or re-localize when expected progress is absent; pixel differences alone are not proof of success.
- Keep mechanic knowledge separate from live-state claims. Preserve durable rules (e.g., Blarglike movement costs battery; flowers add nutrients and stairs descend; Cavebots boundary blocks are indestructible) but refresh position, resources, hazards, and target reachability from current evidence (`strategic_memory`, `game_context`, `gga-1:cavebots:1156`).
- Treat recovery as a verified state transition: perform one start/restart input, check for resumed play, and only then continue. Do not infer that a later screen state was caused by the click (`lifecycle_and_recovery`).
- Use game-specific feedback rather than generic action templates: sustained target-directed fire and evasion for Asteroid Capitalist; resource route and descent for Blarglike; accessible digging followed by economy/defense construction for Cavebots; line alignment and hazard avoidance for Off Line (`gga-1:asteroid_capitalist:340`, `game_context`, `gga-1:cavebots:1988`, `gga-1:off_line:4`).

### Script consolidation decisions

- Keep the common low-level input executor and lifecycle primitives; physical delivery was mostly reliable and failures were generally strategy/validation/measurement issues, not execution errors.
- Consolidate directional movement into parameterized single-step actions with duration limits and feedback checks. Do not retain long directional sweeps or simultaneous-direction combinations as default behaviors; Blarglike rejects nine proposed scripts and battery makes blind repetition costly (`script_changes`, `script_execution`).
- For Cavebots, replace coordinate-specific dig variants with one state-grounded dig primitive that requires a freshly verified reachable target and checks resource gain; blacklist failed/indestructible targets. Preserve only evidence-backed sequences, not duplicated coordinates (`script_changes`, `gga-1:cavebots:324`, `:1156`).
- Keep separate game-specific policies for combat, grid/path routing, excavation/building, and line survival. Do not consolidate those into one gameplay script: their controls, objectives, and useful actions differ.

### Prioritized recommendations

- P1 — Fix observability first: correlate every action/batch with before/after frame and deterministic score, health, resource, and lifecycle deltas. Make outcomes assessable before tuning policies; current 0% outcome coverage makes action efficacy unknown (`measurement_coverage`, `gameplay_outcome_metrics`).
- P2 — Replace open-loop repetition/idle with closed-loop control: one short action or small batch, fresh state check, and early stop/replan when progress or survival does not improve. This targets the common failure mode without assuming pixel-change causality (`input_activity`, `score_progression`).
- P3 — Prioritize Cavebots and Blarglike objective progress: Cavebots should verify accessible resource extraction then execute an early economy/defense build sequence; Blarglike should route to reachable nutrients/battery and stairs with battery-aware single moves (`gga-1:cavebots:1988`, `objective_indicator_metrics`, `game_context`).
- P4 — Improve survival and recovery policies in Asteroid Capitalist and Off Line: actively monitor threats/line alignment, confirm each restart, and resume play promptly instead of leaving long late idle periods. These games show score collapse or a late reset, but exact action causes remain unproven (`gga-1:asteroid_capitalist:1144`, `gga-1:off_line:1984`, `lifecycle_and_recovery`).
- P5 — Gate strategic advice on freshness and latency: require a current frame/state, reject unreachable or contradicted targets, and use local fallback controls when advice is delayed or absent. Measure recommendation-to-execution and outcome before crediting advice (`strategic_requests`, `recommendation_freshness_metrics`).

## Deterministic evidence and metrics

## asteroid_capitalist — v3311-20261223_003200-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v3311-20261223_003200-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 49 change(s) across Battery: 3 increased and 46 decreased; maximum values changed in 0 reading(s); 40 change(s) overlap verified script executions. Progress attribution: 9 passive, 40 action-associated, and 0 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 90.5 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3311-20261223_003200-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 8 increased and 1 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 5 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 97.1 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3311-20261223_003200-gcastarter_r01_04_off_line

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

- Average findings length: 69.0 words across 3 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 12.65s | 9.31s | 10.98s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 17.28s | 3.11s | 4.68s | 9 | 1 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0467 | 10.1135 | 10.1135 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0390 | 94.0543 | 94.0543 | 15 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0392 | 10.4551 | 10.4551 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 10.0427 | 23.0916 | 23.0916 | 11 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
