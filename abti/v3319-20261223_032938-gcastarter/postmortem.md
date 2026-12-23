# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $470 (normalized 0.0816) by 65.2s, then reset to $0 by 71.4s; at 100s it remained $0. Eight lives were visible after restart, while the earlier high-score run showed lives dwindling. Repeated firing/movement dominated play, but only 0% of 70 eligible actions received outcome assessment, so most per-action effectiveness is uncertain. Evidence does show both gains and losses around the same center-aim fire pattern: score +238 and +310 in two intervals, but -280 and later -470 in others. The score reset coincides with the menu/restart interval, but the exact cause is unproven. [gga-1:asteroid_capitalist:816, gga-1:asteroid_capitalist:1196, gga-1:asteroid_capitalist:1392, gga-1:asteroid_capitalist:1552, 216e9d9cd02a42b0b1fc1f5f50ed0b8b, 3a267751a0ce44a8a600b235dc21f49c, 485517887d72497cb7d09698342c54dd, e4c8f4a10f7d4d23a713d602ed38d89e, gameplay_outcome_metrics
Evidence: gga-1:asteroid_capitalist:816, gga-1:asteroid_capitalist:1196, gga-1:asteroid_capitalist:1392, gga-1:asteroid_capitalist:1552, 216e9d9cd02a42b0b1fc1f5f50ed0b8b, 3a267751a0ce44a8a600b235dc21f49c, 485517887d72497cb7d09698342c54dd, e4c8f4a10f7d4d23a713d602ed38d89e

#### Recovery

Start and restart both succeeded: one start took 5.63s and one restart 2.46s (2/2 confirmed). The menu is visible at 69.6s; restart input completed around 71s, after which gameplay continued. Recovery was effective at resuming the run, but the restart appears to have discarded accumulated score; whether this is intended game behavior or a trace/state issue is uncertain.
Evidence: 1312bea949ff44f6acd1c4e8e519fcc6, fbd1ff04a6434905bfcbea4a9a0b39ae, gga-1:asteroid_capitalist:1392, restart-click-play-7ff8c5d8e5e3, gga-1:asteroid_capitalist:1456

#### Execution

No script execution failures, but five validation failures rejected the named generic scripts (aim_and_fire, fly_{up,down,left,right}_fire); 86 steps completed and one remained unverified. Repeated center-aim fire produced large score gains in some intervals and losses/no gains in others; evidence does not establish that action caused those changes. Movement-only arrow/W combinations showed no recorded score gain in cited intervals. Long identical firing sequences persisted after the score reset, with no recovery of score. [3a267751a0ce44a8a600b235dc21f49c, 485517887d72497cb7d09698342c54dd, e4c8f4a10f7d4d23a713d602ed38d89e, a448839638d746aabcffb748ab2c1439]
Evidence: 3a267751a0ce44a8a600b235dc21f49c, 485517887d72497cb7d09698342c54dd, e4c8f4a10f7d4d23a713d602ed38d89e, a448839638d746aabcffb748ab2c1439

#### Strategic LLM

Recommendations correctly identified the core mechanic—aim toward enemies and fire—and sometimes described visible enemy clusters. Early right-aim fire was followed by score rising from $0 to $20; an up-aim interval had a recorded -$40 change, so recommendation contribution is mixed and causality is not established. Eight responses arrived with mean latency 7.31s; one request failed with HTTP 502 and one was unanswered. Seven of eight spatially correlated recommendations were stale by execution, with median source-to-execution delay 14.66s. Long requested holds were truncated: a 3s hold lasted 0.6s and was unconfirmed. [2c3849a7394b4bd386f2c7477a42d311, f96a08c06401499c9aa216ad833031b6, e8a01ef0f4a54ade8e4f1f48d069fb1d, strategic_performance_metrics, recommendation_freshness_metrics, 056e4f1d298642868a11debef2aeb043]
Evidence: 2c3849a7394b4bd386f2c7477a42d311, f96a08c06401499c9aa216ad833031b6, e8a01ef0f4f1f48d069fb1d, 056e4f1d298642868a11debef2aeb043

#### OCR

OCR reliably surfaced menu instructions and some score values, including $230/$240/$460, but much of the in-play text is noisy or low-confidence. No failure messages were detected; 2,586 recognized OCR regions remained awaiting strategic assessment, so there is no reliable failure-message diagnosis from this run.
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1392, gga-1:asteroid_capitalist:1196, gameplay_failure_metrics, current_state_metrics

#### Memory

Strategic memory retained useful mechanics and targeting guidance, including mouse aim + left-click fire and the need to aim toward enemy locations. However, it repeatedly reused stale spatial coordinates and continued recommending/testing aim patterns without integrating clearly measured outcomes; some entries also incorrectly described score as $0 while the active run had accumulated score. Retained memory was useful as a control reminder but weak as adaptive, verified learning.
Evidence: strategic_memory, 2c3849a7394b4bd386f2c7477a42d311, a6b0cd3858594f239e95de0eca5a730c, 0fae3861f7ab4cc98c1a05eb287baef5

#### Prioritized recommendations

1. Protect accumulated score: when the menu appears after a high score, determine whether restart resets score and avoid restarting unless necessary; if restart is required, treat it as a fresh scoring run and seek immediate targets. The run lost its $470 benchmark score at the restart boundary. (evidence: gga-1:asteroid_capitalist:1392, gga-1:asteroid_capitalist:1456)
2. Replace fixed, repeated center-fire with short aim-and-fire bursts based on the latest screen, then re-read score and lives before repeating. Stop or change aim after score stagnates or declines; do not attribute pixel changes alone to hits. (evidence: input_activity, recommendation_freshness_metrics, gameplay_outcome_metrics, 3a267751a0ce44a8a600b235dc21f49c, 485517887d72497cb7d09698342c54dd)
3. Reduce strategic latency and stale spatial recommendations: prioritize a quick local targeting policy or shorter response/execution cycle, since median source-to-execution delay was 14.66s and seven spatial recommendations were stale. (evidence: recommendation_freshness_metrics, strategic_performance_metrics)
4. Fix rejected generic action scripts and verify long-hold execution behavior; five scripts failed validation and strategic 3s holds were truncated to at most 0.6s in cited evidence. (evidence: script_execution, 056e4f1d298642868a11debef2aeb043)
5. Improve outcome instrumentation and targeted OCR for score/lives so action effectiveness, score resets, and failure states can be distinguished with confidence; current action assessment is 0/70 and failure-message detection is zero. (evidence: gameplay_outcome_metrics, gameplay_failure_metrics, current_state_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score remained 1 (normalized 0) on Floor 1 with 1 nutrient; no descent is evidenced. Movement consumed battery and repeatedly revisited directions; the long rightward sequence (10 actions) is especially concerning, but its exact tile-by-tile effectiveness is unverified. Battery pickups did occur (e.g., 45→50), showing some recovery; resource and score changes do not establish which movement caused them. Outcome assessment is weak: 0/83 executions assessed despite substantial trace coverage.
Evidence: benchmark_score, score_progression, gameplay_outcome_metrics, objective_indicator_metrics, executions, input_activity, representative_screenshots, gga-1:blarglike:1992

#### Recovery

The initial start was confirmed in about 1.4 s; one restart was confirmed but took about 14.0 s. Restart recovery therefore worked, but was slow. The trace does not show a later confirmed start/restart opportunity or a second scored run; the final state is still active with battery 6 and a pending action, so terminal success/failure is uncertain.
Evidence: start_restart_metrics, script_execution, current_state_metrics, gga-1:blarglike:1992

#### Execution

Physical input delivery was generally reliable: 97 steps completed, 1 partial, and no mismatches or execution failures. However, 8 proposed directional scripts failed validation, and actions were often repeated in batches without outcome assessment. One final navigate-to-stairs action is pending/unconfirmed. Longer holds are risky because inputs during animation are ignored; avoid batching stale directions.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, current_state_metrics

#### Strategic LLM

Strategic advice correctly recognized the score rule, battery constraint, and need to collect nutrients/reach stairs, but execution contribution appears poor: directions were generic, recommendations were stale by a median ~34 s from source to execution, and strategic actions repeated right/left/exploration without measured score gain. Several findings misidentified player/item locations or contradicted later battery state; thus spatial advice quality was unreliable. No causal claim that the advice caused the score outcome is supported.
Evidence: strategic_memory, recommendation_freshness_metrics, strategic_requests, strategic_performance_metrics, score_progression

#### OCR

OCR captured resource/status fragments (including Battery and Nutrients:1), but the metric classifies all 2,517 recognized message regions as awaiting strategic assessment and none as classified failure messages. Low-confidence fragments and noisy text make reliable instruction/failure interpretation unclear. No failure message was detected; absence of detection is not proof none appeared.
Evidence: gameplay_failure_metrics, representative_ocr_messages, current_state_metrics

#### Memory

Useful retained memory included the core mechanics (score = floor × nutrients, battery cost per move, flowers/batteries, stairs) and a need for purposeful navigation. It was not reliably updated: later entries repeated generic collect-and-explore advice, stale coordinates/status, and inconsistent target identities. No persistent transfer beyond this episode is evidenced.
Evidence: strategic_memory, game_context, recommendation_freshness_metrics

#### Prioritized recommendations

1. Replace directional wandering with a fresh-state, tile-based plan: identify player, reachable battery/flower, and stairs; prioritize nutrient gains and battery pickups only when route cost is justified, then descend. Confirm position/resource after each short action and replan. (evidence: benchmark_score, score_progression, strategic_memory, input_activity, representative_screenshots)
2. Enforce recommendation freshness and outcome feedback: discard queued actions after state changes, execute one step then observe, and stop repeating a direction when no verified progress is seen. This directly addresses the ~34 s median source-to-execution lag and repeated-action bursts. (evidence: recommendation_freshness_metrics, input_activity, gameplay_outcome_metrics)
3. Fix strategic script validation and action assessment instrumentation. Eight directional scripts were rejected and 0/83 eligible actions received outcome labels, preventing reliable learning about effective routes or wall bumps. (evidence: script_execution, gameplay_outcome_metrics, gameplay_failure_metrics)
4. Improve OCR prioritization for concise, actionable HUD/instruction text (Battery, nutrients, floor, score, terminal prompt), and classify message regions instead of leaving all recognized messages awaiting assessment. (evidence: gameplay_failure_metrics, representative_ocr_messages)
5. Reduce restart latency and ensure lifecycle recovery is followed by a verified fresh run state before gameplay resumes. (evidence: start_restart_metrics, current_state_metrics)

### cavebots

**Status:** complete

#### Gameplay

Poor result: raw score 91 s (normalized 0.1517), with defeat at 00:01:31 and only 2 tiles excavated; no effective defense/base-destruction progress is established. Early play repeatedly attempted digs against unreachable/indestructible targets, then spent much of the run on repeated dig and move inputs without demonstrating construction of generators, turrets, or factories. The trace does not support per-action effectiveness labels (0/77 assessed), so action outcomes below are limited to correlated tooltip/resource evidence.
Evidence: score_progression, gga-1:cavebots:1912, gga-1:cavebots:312, gga-1:cavebots:468, gga-1:cavebots:968, gga-1:cavebots:1316, gga-1:cavebots:1732, gameplay_outcome_metrics, script_changes

#### Recovery

Start/restart effectiveness is uncertain: metrics report 0 start/restart events and 1 restart opportunity marked started but unconfirmed at 96.2 s. A restart keypress and a PLAY click were physically recorded, but the last execution is unverified and the final screenshot remains on the title screen; no confirmed second battle start or score improvement is shown.
Evidence: start_restart_metrics, 9fef842235cb4a46945db1dc27a5fa94, 1781232a0ea74b2b94017e4ee1113f83, 8896cee3ec0047f6a37c5b3449637e98, gga-1:cavebots:1992

#### Execution

Physical inputs were mostly delivered (83 completed verified steps overall; 11 script-validation failures, 0 execution failures). Effective-looking pattern: digging where the tooltip says “Diggable block”/“LMB to dig here” yielded a Harvester-related observation and resource indicators later showed Iron 1, Stone 2; however exact attribution to individual clicks is not certain. Ineffective pattern: repeated clicks on locations reporting “Unreachable block” / “can't dig here,” especially repeated dig_right at the boundary, and repeated right-click move orders without observed strategic conversion. One scroll_right was pending/partial. Eleven rejected scripts indicate a serious validation/targeting mismatch.
Evidence: script_execution, step_status_counts, gameplay_outcome_metrics, gga-1:cavebots:968, gga-1:cavebots:984, gga-1:cavebots:1316, gga-1:cavebots:1732, 84916102f6824ae4a52a69c9f9765740

#### Strategic LLM

Strategic advice was directionally aware of objectives and mechanics, but contribution was weak and execution stale: 12 requests, 10 responses, mean latency 7.48 s; 22/24 spatial recommendations were stale at execution. Advice shifted among digging around the Core, pushing east despite an indestructible boundary, then moving into forest, without establishing a viable build/defense sequence. Scripts were generally generated and physically completed, but no outcome assessment verifies their benefit. One request remained unanswered.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_requests, script_changes

#### OCR

OCR surfaced useful control/context hints and clear failure feedback: “Unreachable block,” “Error: can’t dig here,” “Outer block (indestructible),” “>> LMB to dig here,” “>> RMB to move here,” and a Harvester tooltip describing iron collection. It also captured defeat and the 00:01:31 duration. Despite this, 1,287 recognized text regions were awaiting strategic classification and none were classified; repeated OCR text was noisy/redundant. No separate execution failure messages were recorded.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:312, gga-1:cavebots:968, gga-1:cavebots:984, gga-1:cavebots:1912, current_state_metrics

#### Memory

Retained memory usefully recorded left-click digging, right-click Core movement, Q/W/E/R building, adjacency constraints, and the indestructible boundary. However, memory repeatedly asserted uncertain spatial interpretations and carried stale coordinates/findings into later recommendations; the eastward strategy conflicted with the observed indestructible-block hint. Useful retained knowledge was therefore not reliably converted into timely, verified action.
Evidence: strategic_memory, gga-1:cavebots:312, gga-1:cavebots:496, gga-1:cavebots:984, gga-1:cavebots:1732

#### Prioritized recommendations

1. Gate every dig on a fresh hover/tooltip and current Core-relative adjacency; after “Unreachable block,” “can't dig here,” or “Outer block (indestructible),” stop repeating that coordinate and select a confirmed diggable adjacent tile. This directly targets the largest observed waste pattern. (evidence: gga-1:cavebots:96, gga-1:cavebots:312, gga-1:cavebots:468, gga-1:cavebots:1732, script_changes)
2. Replace the open-loop digging sequence with a validated economic/defense build order: gather enough resources, then confirm generator/turret/factory placement and construction via tooltip/resource/state change before proceeding. No evidence confirms any such building was completed, while defeat followed at 91 s. (evidence: game_context, gga-1:cavebots:984, gga-1:cavebots:1912, score_progression)
3. Reduce strategic latency and spatial staleness: request advice less often but only after fresh observations, invalidate queued coordinates when the view/Core changes, and stop submitting old plans after feedback contradicts them. (evidence: strategic_llm, recommendation_freshness_metrics, strategic_requests)
4. Harden script validation and recovery confirmation: reject invalid targets before registering scripts, and verify defeat-screen dismissal, PLAY, and active-battle state before counting a restart as successful. (evidence: script_execution, script_changes, start_restart_metrics, 8896cee3ec0047f6a37c5b3449637e98)
5. Classify only salient OCR messages and deduplicate persistent HUD text; prioritize contextual hints and failure messages for immediate policy updates rather than leaving all 1,287 recognized regions unclassified. (evidence: gameplay_failure_metrics, gga-1:cavebots:968, gga-1:cavebots:1732)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0269). The run repeatedly built scores to about 18–21, then lost most of that progress and restarted; score accumulation was not sustained. The game explicitly rewards staying on the green line, collecting blue health squares, and avoiding orange hazards. Repeated 200 ms directional holds show active attempts, but outcomes cannot reliably be assigned to specific key patterns because no gameplay executions were outcome-assessed and score/health deltas are absent. Screenshots show the player at varying positions relative to the line and hazards, but pixels alone do not establish action causality.
Evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:852, gga-1:off_line:916, gga-1:off_line:1332, gga-1:off_line:1492, gga-1:off_line:1660, gga-1:off_line:1996

#### Recovery

Start was confirmed once in 0.81 s. There were 13 restart opportunities, 12 confirmed, averaging 3.45 s; one remained unconfirmed. Recovery worked, but restart overhead was substantial and repeated restarts did not prevent later losses. The initial start was faster than the average restart.
Evidence: 7f644a00e1a84241bb33849283e89e11, 074bf3aaf91b4fdd93f5f383a1d93390, 16dd79fad14d42af9589af1706df3106, 742dd01a5ea246e5bf80561edfe0332a

#### Execution

Execution reliability was high: 181 completed steps, no partial/mismatch/failed steps, with one unverified step; 175 of 181 were physically confirmed. Directional inputs included single arrows and diagonal combinations, plus idle periods. Repeated holds—especially Down+Left, Left, Right, and Up—are observed but cannot be labeled effective or ineffective from deterministic outcome metrics. Two active-state idle intervals (2.6–4.0 s and 42.6–45.6 s) merit review; the latter coincided with score rising from 6 to 20, but passive/action attribution is unavailable.
Evidence: 006f8c85fac64968b9f7e2693f99fa19, step_status_counts, input_activity, gga-1:off_line:852, gga-1:off_line:916

#### Strategic LLM

15 strategic requests produced 12 responses (mean latency 1.64 s); no failures or timeouts were counted. However, no strategic recommendations, findings, or correlated executions were supplied, so recommendation quality and contribution to score are unknown. No strategic memory entries are present.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics, strategic_memory

#### OCR

OCR repeatedly captured the actionable instructions: stay on the green line, collect blue squares to increase health, avoid orange squares, and use arrow keys; the title screen says Space starts/restarts. No failure messages were detected, and current-state failure-message count is zero. The many OCR-recognized instruction strings are repeated screen text, not distinct failure messages.
Evidence: gga-1:off_line:4, gga-1:off_line:108, gga-1:off_line:1996, gameplay_failure_metrics, current_state_metrics

#### Memory

No strategic-memory records are supplied, so retained or reused memory cannot be established. The game instructions themselves are consistently visible in OCR, but there is no evidence they were converted into persistent memory or used to guide later actions.
Evidence: strategic_memory, gga-1:off_line:4, gameplay_failure_metrics

#### Prioritized recommendations

1. Replace long, repeated directional holds with short feedback-controlled steering: inspect the line/player position after each brief input, correct toward the green line, and avoid committing to a direction across changing hazards. The current trace has repeated same-direction bursts and repeated collapses from scores near 19–21 to low single digits; exact causal action patterns remain unverified. (evidence: input_activity, score_progression, gga-1:off_line:212, gga-1:off_line:916, gga-1:off_line:1492)
2. Use the explicit survival priorities: remain on the green line first, avoid orange squares, and collect blue squares when reachable without sacrificing line alignment. Treat the blue square as health support, not a reason to leave the scoring line unless visual state indicates a safe opportunity. (evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:852)
3. Shorten restart recovery and verify each restart immediately; the 3.45 s average is notably slower than the 0.81 s initial start, and one restart was unconfirmed. Avoid spending remaining episode time on repeated start probes without checking for active play. (evidence: start_restart_metrics, 742dd01a5ea246e5bf80561edfe0332a, 16dd79fad14d42af9589af1706df3106)
4. Improve action-outcome instrumentation before drawing stronger conclusions: correlate each executed input with score and health changes or reviewed before/after states. Current gameplay outcome assessment is 0/112 and score/health change coverage is zero, so the apparent failures of particular arrow patterns cannot be attributed confidently. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, executions)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Across games, action-outcome assessment is absent or near-zero (asteroid 0/70, blarglike 0/83, cavebots 0/77, off_line 0/112); score/resource changes therefore cannot reliably teach the agent which actions worked. [gameplay_outcome_metrics]
- Spatial recommendations routinely arrive too late to use: median source-to-execution lag is about 14.7 s in asteroid_capitalist, 34.2 s in blarglike, and 16.2 s in cavebots; most spatial recommendations are stale by execution. [recommendation_freshness_metrics]
- Each game has validation-rejected scripts (5 asteroid, 8 blarglike, 11 cavebots), while physical execution failures are rare or absent. Fix action/script validation before adding more complex strategies. [script_execution]
- OCR text is largely left unclassified despite actionable instructions and error/status signals; prioritize salient state changes and deduplicate persistent HUD text rather than routing thousands of regions for strategic assessment. [gameplay_failure_metrics]

### Game-specific problems

- asteroid_capitalist: The run reached $470 (normalized 0.0816) but fell to $0 around the restart/menu boundary and stayed there; cause is uncertain. Score gains and losses occurred under similar fire patterns, so fixed center-fire lacks dependable evidence of benefit. [score_progression, gga-1:asteroid_capitalist:1392, gga-1:asteroid_capitalist:1456, gameplay_outcome_metrics]
- blarglike: Score remained 1 (normalized 0), with no evidenced descent. Directional wandering and stale queued movement did not produce verified objective progress; final battery was 6 and the last navigation action was pending. [benchmark_score, score_progression, recommendation_freshness_metrics, gga-1:blarglike:1992]
- cavebots: Score was 91 s (normalized 0.1517), with defeat at 91 s and only two excavated tiles reported. Repeated unreachable/indestructible-target digging and no verified economic/defense build sequence are the main strategic failures; the attempted restart was unconfirmed. [score_progression, gga-1:cavebots:312, gga-1:cavebots:984, gga-1:cavebots:1912, gga-1:cavebots:1992]
- off_line: Score peaked around 21 but repeatedly collapsed to low single digits; 13 restart attempts consumed time without sustaining progress. The explicit line/hazard/health instructions were not converted into a verified feedback-controlled policy. [score_progression, gga-1:off_line:4, gga-1:off_line:532, gga-1:off_line:632, start_restart_metrics]

### Transferable gameplay knowledge

- Use short action-observe-replan loops: stale plans are especially costly in spatial games, and no run supports reliable action attribution from long repeated batches. Treat a score/resource change as state evidence, not proof that a particular preceding action caused it. [recommendation_freshness_metrics, gameplay_outcome_metrics]
- Make each game’s objective rule operational: target and fire in asteroid_capitalist; collect nutrients, manage battery, and reach stairs in blarglike; dig only currently reachable blocks and convert resources into defenses in cavebots; stay on the green line, avoid orange hazards, and collect blue health squares when safe in off_line. [strategic_memory, gga-1:asteroid_capitalist:4, gga-1:blarglike:1308, gga-1:cavebots:96, gga-1:off_line:4, gga-1:off_line:632]
- Use explicit failure/tooltips as immediate policy constraints: stop retrying a coordinate after unreachable/can’t-dig feedback, and treat restart/menu states as lifecycle transitions requiring fresh confirmation. [gga-1:cavebots:312, gga-1:cavebots:468, gga-1:asteroid_capitalist:1392, current_state_metrics]

### Script consolidation decisions

- Consolidate blarglike’s move/explore direction variants into four validated short directional primitives; discard duplicate aliases and avoid long repeated direction batches. Retain navigate_to_stairs only as a conditional, freshly verified multi-step plan. [script_changes, script_execution]
- Consolidate cavebots’ many coordinate-specific dig scripts into a small set of parameterized, fresh-tooltip-validated click actions plus a verified build/move action. Retire rejected variants and do not preserve boundary-coordinate scripts that trigger unreachable/indestructible feedback. [script_changes, gga-1:cavebots:312, gga-1:cavebots:984]
- For asteroid_capitalist, replace many aim/fire variants with one short burst primitive whose target is supplied from the latest observation; remove rejected fly_*_fire/aim_and_fire variants until schema validation and hold duration are verified. [script_changes, script_execution, recommendation_freshness_metrics]
- For off_line, keep a minimal arrow/diagonal input set and lifecycle Space action; do not encode fixed long steering scripts absent outcome evidence. No strategic scripts were proposed, so avoid adding game-specific script complexity before feedback control is measured. [script_execution, script_changes, gameplay_outcome_metrics]

### Prioritized recommendations

- P1 — Add and validate per-action outcome feedback (score, resources, health, objective indicators) and classify salient OCR errors/status. This is the cross-game prerequisite for reliable learning and prevents overclaiming action causality. [gameplay_outcome_metrics, gameplay_failure_metrics]
- P2 — Enforce freshness: execute one short step from the latest state, invalidate queued coordinates/directions after observations or state transitions, then replan. Prioritize blarglike and cavebots, where advice execution lag is longest and spatial plans go stale. [recommendation_freshness_metrics]
- P3 — Prioritize game-specific score policy: protect asteroid score and verify restart cost; navigate blarglike by current tile/resource state toward nutrients and stairs; in cavebots require reachable dig feedback and a confirmed resource-to-defense build order; in off_line steer onto/stay on the green line while avoiding orange hazards. [score_progression, gga-1:asteroid_capitalist:1392, gga-1:blarglike:1992, gga-1:cavebots:1912, gga-1:off_line:4]
- P4 — Repair rejected script schemas and verify hold/recovery completion before relying on them. Physical delivery is mostly reliable, so validation and confirmation are the higher-value harness fixes than broad input transport changes. [script_execution, start_restart_metrics]
- P5 — Reduce unnecessary restarts and confirm state immediately after any restart. Off_line’s repeated restarts and asteroid’s score loss at the restart boundary make lifecycle decisions directly score-relevant; cavebots’ final restart was unconfirmed. [start_restart_metrics, score_progression, current_state_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v3319-20261223_032938-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2586; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2586.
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

- Average findings length: 75.8 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3319-20261223_032938-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 76 change(s) across Battery: 5 increased and 71 decreased; maximum values changed in 0 reading(s); 70 change(s) overlap verified script executions. Progress attribution: 6 passive, 64 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2517; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2517.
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

- Average findings length: 88.0 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3319-20261223_032938-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 12 change(s) across Energy, Stone: 10 increased and 2 decreased; maximum values changed in 0 reading(s); 12 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1287; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1287.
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

- Average findings length: 94.8 words across 10 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3319-20261223_032938-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1811; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1811.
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
| asteroid_capitalist | 5.63s | 2.46s | 4.05s | 2 | 0 |
| blarglike | 1.40s | 13.96s | 7.68s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | 0.81s | 3.45s | 3.26s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 200 | 157 | 0 | 0 | 0 |
| blarglike | 213 | 135 | 176 | 0 | 0 |
| cavebots | 172 | 0 | 330 | 0 | 0 |
| off_line | 363 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/70 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/83 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/77 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/112 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 79/84 (94.0%) | 70/84 (83.3%) | 63/84 (75.0%) | 0/84 (0.0%) | 0/84 (0.0%) | 31/84 (36.9%) |
| blarglike | 94/95 (98.9%) | 83/95 (87.4%) | 58/95 (61.1%) | 0/95 (0.0%) | 78/95 (82.1%) | 36/95 (37.9%) |
| cavebots | 82/84 (97.6%) | 77/84 (91.7%) | 0/84 (0.0%) | 68/84 (81.0%) | 59/84 (70.2%) | 25/84 (29.8%) |
| off_line | 175/181 (96.7%) | 112/181 (61.9%) | 0/181 (0.0%) | 0/181 (0.0%) | 0/181 (0.0%) | 174/181 (96.1%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 70 | 0 | 0 | 0 | 0 | 0 | 0/70 |
| blarglike | 83 | 0 | 0 | 0 | 0 | 0 | 0/83 |
| cavebots | 77 | 0 | 0 | 0 | 0 | 0 | 0/77 |
| off_line | 112 | 0 | 0 | 0 | 0 | 0 | 0/112 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 8 | 5.40s / 6.60s | 9.26s / 14.38s | 14.66s / 20.98s | N/A |
| blarglike | 20 | 4.80s / 5.00s | 29.43s / 50.76s | 34.23s / 54.96s | N/A |
| cavebots | 24 | 5.50s / 6.60s | 10.79s / 23.56s | 16.18s / 29.56s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 7 | 1 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 22 | 2 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0280 | 0.0370 | 0.0370 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0036 | 0.0045 | 0.0045 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0319 | 0.0391 | 0.0391 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0010 | 0.0044 | 200 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 9 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2312 | 0.4147 | 0.5108 | 200 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.1785 | 0.4042 | 0.4042 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 200 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0029 | 0.0134 | 200 |
| asteroid_capitalist | Strategic request interval (P09) | 10.2158 | 14.8906 | 14.8906 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.3783 | 9.0029 | 9.0029 | 10 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.4104 | 9.0360 | 9.0360 | 10 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 125.7628 | 174.1946 | 223.4338 | 380 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.2173 | 138.4339 | 223.4338 | 200 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 144.5723 | 178.5449 | 215.7766 | 180 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `0fae3861f7ab4cc98c1a05eb287baef5`: 14.891s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0021, P03=0.0301, P04=0.0002, P05=0.0000, P06=0.3401, P07=0.1878, P08=1.0000, P08_processing_duration=0.0006, P09=14.8906, P10=5.9821, P11=6.0122, P12=151.3794, P12_agent_process=100.2912, P12_ppocr_worker_process=151.3794 | 1 |
| asteroid_capitalist | Delayed `c43d5035e1c54801b9ad4e7acef1ebf2`: 10.438s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0039, P03=0.0331, P04=0.0004, P05=0.0000, P06=0.4227, P07=0.4042, P08=3.0000, P08_processing_duration=0.0007, P09=10.4378, P10=9.0029, P11=9.0360, P12=215.7766, P12_agent_process=124.5504, P12_ppocr_worker_process=215.7766 | 1 |
| asteroid_capitalist | Delayed `85040ea955274fc8b1d82af40d12edcd`: 10.287s vs 10.000s | N/A | N/A | P01=0.0246, P02=0.0036, P03=0.0285, P04=0.0004, P06=0.2734, P07=0.2578, P08=2.0000, P08_processing_duration=0.0005, P09=10.2870, P12=146.8027, P12_agent_process=100.4998, P12_ppocr_worker_process=146.8027 | 1 |
| asteroid_capitalist | Delayed `6e62d72377ce4a4a90700e814b8bcbda`: 10.258s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0045, P03=0.0344, P04=0.0002, P05=0.0000, P06=0.2403, P07=0.2224, P08=3.0000, P08_processing_duration=0.0021, P09=10.2576, P10=7.9597, P11=7.9941, P12=142.4622, P12_agent_process=101.1878, P12_ppocr_worker_process=142.4622 | 1 |
| asteroid_capitalist | Delayed `c36722e793b9473ab3670217683ca9f2`: 10.220s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0043, P03=0.0319, P04=0.0003, P06=0.2290, P07=0.1876, P08=3.0000, P08_processing_duration=0.0004, P09=10.2200, P10=7.7178, P11=7.7497, P12=188.5969, P12_agent_process=100.4752, P12_ppocr_worker_process=188.5969 | 1 |
| asteroid_capitalist | Delayed `056e4f1d298642868a11debef2aeb043`: 10.212s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0040, P03=0.0324, P04=0.0002, P05=0.0000, P06=0.2198, P07=0.1785, P08=3.0000, P08_processing_duration=0.0006, P09=10.2115, P10=7.4274, P11=7.4598, P12=167.7350, P12_agent_process=133.8690, P12_ppocr_worker_process=167.7350 | 1 |
| asteroid_capitalist | Delayed `c443adb77f0e4f97a60684b4c7d2558d`: 10.145s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0035, P03=0.0316, P04=0.0005, P05=0.0000, P06=0.2169, P07=0.1124, P08=2.0000, P08_processing_duration=0.0006, P09=10.1450, P10=7.3293, P11=7.3609, P12=143.1845, P12_agent_process=100.7110, P12_ppocr_worker_process=143.1845 | 1 |
| asteroid_capitalist | Delayed `feb242ea08284f25894d0efa4baf1830`: 10.105s vs 10.000s | N/A | N/A | P01=0.0247, P02=0.0040, P03=0.0293, P04=0.0003, P05=0.0000, P06=0.1235, P07=0.0749, P08=3.0000, P08_processing_duration=0.0004, P09=10.1049, P10=7.9591, P11=7.9884, P12=136.2746, P12_agent_process=100.5491, P12_ppocr_worker_process=136.2746 | 1 |
| asteroid_capitalist | Delayed `2c3849a7394b4bd386f2c7477a42d311`: 10.067s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0023, P03=0.0311, P04=0.0002, P05=0.0000, P06=0.1326, P07=0.0782, P08=2.0000, P08_processing_duration=0.0005, P09=10.0674, P10=7.2694, P11=7.3005, P12=146.1321, P12_agent_process=180.3879, P12_ppocr_worker_process=146.1321 | 1 |
| asteroid_capitalist | Delayed `a6b0cd3858594f239e95de0eca5a730c`: 10.060s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0033, P03=0.0337, P04=0.0002, P05=0.0000, P06=0.1964, P07=0.0255, P08=1.0000, P08_processing_duration=0.0001, P09=10.0598, P10=6.0721, P11=6.1058, P12=152.8691, P12_agent_process=100.9041, P12_ppocr_worker_process=152.8691 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0328 | 0.0391 | 0.0391 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0031 | 0.0060 | 0.0060 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0373 | 0.1635 | 0.1635 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0033 | 213 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.2596 | 0.8107 | 0.9371 | 213 |
| blarglike | Event loop scheduling delay (P07) | 0.0863 | 3.9675 | 3.9675 | 16 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 3.0000 | 4.0000 | 213 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0021 | 0.0047 | 213 |
| blarglike | Strategic request interval (P09) | 10.1638 | 10.3993 | 10.3993 | 15 |
| blarglike | Strategic inference duration (P10) | 7.5424 | 8.1535 | 8.1535 | 15 |
| blarglike | Total strategic request duration (P11) | 7.5774 | 8.1884 | 8.1884 | 15 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 137.4772 | 186.9809 | 221.7184 | 411 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.4311 | 162.6972 | 199.3426 | 213 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.3968 | 193.5196 | 221.7184 | 198 |
| blarglike | Delayed strategic requests | N/A | N/A | 13 | 13 |
| blarglike | Delayed `3ab03b4237e645eabdbcbf54521315e9`: 10.399s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0031, P03=0.0373, P04=0.0003, P05=0.0000, P06=0.4472, P07=0.3589, P08=2.0000, P08_processing_duration=0.0002, P09=10.3993, P10=8.1278, P11=8.1651, P12=154.8427, P12_agent_process=168.8087, P12_ppocr_worker_process=154.8427 | 1 |
| blarglike | Delayed `689d4cecff224f76bcacea6d9f2bf1ed`: 10.363s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0027, P03=0.0345, P04=0.0003, P05=0.0000, P06=0.4846, P07=0.3279, P08=3.0000, P08_processing_duration=0.0014, P09=10.3629, P10=7.7453, P11=7.7799, P12=146.6714, P12_agent_process=162.9188, P12_ppocr_worker_process=146.6714 | 1 |
| blarglike | Delayed `4e4d8460b40f48758992dfbcc0c7fb86`: 10.350s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0049, P03=0.0393, P04=0.0003, P05=0.0000, P06=0.4923, P07=0.3100, P08=3.0000, P08_processing_duration=0.0015, P09=10.3498, P10=8.1033, P11=8.1426, P12=188.1186, P12_agent_process=100.3596, P12_ppocr_worker_process=188.1186 | 1 |
| blarglike | Delayed `1683ef0f69774326add905cb1c13febb`: 10.262s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0033, P03=0.0370, P04=0.0002, P05=0.0000, P06=0.5313, P07=0.2242, P08=3.0000, P08_processing_duration=0.0013, P09=10.2617, P10=8.1127, P11=8.1497, P12=148.6926, P12_agent_process=117.7083, P12_ppocr_worker_process=148.6926 | 1 |
| blarglike | Delayed `88f1a715865f4df7aed23b8174086d8d`: 10.239s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0060, P03=0.0372, P04=0.0003, P05=0.0000, P06=0.4810, P07=0.2005, P08=3.0000, P08_processing_duration=0.0002, P09=10.2386, P10=7.8088, P11=7.8461, P12=144.8700, P12_agent_process=163.9868, P12_ppocr_worker_process=144.8700 | 1 |
| blarglike | Delayed `435f791f6956436ba80d9e3e8635743e`: 10.223s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0055, P03=0.0393, P04=0.0002, P06=0.1844, P07=0.1835, P08=3.0000, P08_processing_duration=0.0003, P09=10.2235, P12=159.7280, P12_agent_process=100.7394, P12_ppocr_worker_process=159.7280 | 1 |
| blarglike | Delayed `f0e472e33344442a956fc36a77e1db55`: 10.212s vs 10.000s | N/A | N/A | P01=0.0352, P02=0.0045, P03=0.0400, P04=0.0003, P05=0.0000, P06=0.3543, P07=0.1713, P08=3.0000, P08_processing_duration=0.0005, P09=10.2120, P10=7.8483, P11=7.8883, P12=143.7001, P12_agent_process=113.8840, P12_ppocr_worker_process=143.7001 | 1 |
| blarglike | Delayed `39c491f604cd4075a94e2d3cf1360c6b`: 10.164s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0045, P03=0.1622, P04=0.0003, P05=0.0000, P06=0.4997, P07=0.0010, P08=3.0000, P08_processing_duration=0.0015, P09=10.1638, P10=6.2694, P11=6.4316, P12=168.4595, P12_agent_process=100.1952, P12_ppocr_worker_process=168.4595 | 1 |
| blarglike | Delayed `2f6bf2952d524db7897441601c084272`: 10.037s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0023, P03=0.0357, P04=0.0011, P05=0.0000, P06=0.4482, P07=0.0012, P08=2.0000, P08_processing_duration=0.0014, P09=10.0371, P10=7.1561, P11=7.1918, P12=177.3311, P12_agent_process=99.6955, P12_ppocr_worker_process=177.3311 | 1 |
| blarglike | Delayed `b907e5ded2d04208987cc13a6ccd4349`: 10.037s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0026, P03=0.0354, P04=0.0006, P05=0.0000, P06=0.4828, P07=0.0009, P08=2.0000, P08_processing_duration=0.0017, P09=10.0368, P10=7.3227, P11=7.3581, P12=166.2168, P12_agent_process=109.6437, P12_ppocr_worker_process=166.2168 | 1 |
| blarglike | Delayed `08ee8354734d40928487116943bc5904`: 10.037s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0032, P03=0.0350, P04=0.0003, P06=0.1369, P07=0.0008, P08=3.0000, P08_processing_duration=0.0005, P09=10.0366, P10=7.5424, P11=7.5774, P12=182.8864, P12_agent_process=101.3263, P12_ppocr_worker_process=182.8864 | 1 |
| blarglike | Delayed `27b6c00513914f32ba492e1ef220f554`: 10.036s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0034, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.1557, P07=0.0006, P08=2.0000, P08_processing_duration=0.0001, P09=10.0361, P10=8.1535, P11=8.1884, P12=166.3545, P12_agent_process=101.3480, P12_ppocr_worker_process=166.3545 | 1 |
| blarglike | Delayed `28d935ec95704786884a54e52a7ebe6b`: 10.032s vs 10.000s | N/A | N/A | P01=0.0345, P02=0.0023, P03=0.0659, P04=0.0007, P05=0.0000, P06=0.0350, P07=0.0008, P08=2.0000, P08_processing_duration=0.0001, P09=10.0322, P10=3.1809, P11=3.2468, P12=167.1371, P12_agent_process=116.4781, P12_ppocr_worker_process=167.1371 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0276 | 0.0376 | 0.0376 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0038 | 0.0086 | 0.0086 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0330 | 0.0403 | 0.0403 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0022 | 0.0055 | 172 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| cavebots | Gameplay callback duration (P06) | 0.3227 | 0.8185 | 0.8689 | 172 |
| cavebots | Event loop scheduling delay (P07) | 0.0512 | 0.3402 | 0.3402 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 172 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0020 | 0.0078 | 172 |
| cavebots | Strategic request interval (P09) | 10.1280 | 10.3717 | 10.3717 | 11 |
| cavebots | Strategic inference duration (P10) | 7.6152 | 9.4537 | 9.4537 | 11 |
| cavebots | Total strategic request duration (P11) | 7.6527 | 9.4909 | 9.4909 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 145.6560 | 183.4623 | 200.7986 | 322 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.7407 | 187.4020 | 200.7986 | 172 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.1813 | 179.8657 | 188.9734 | 150 |
| cavebots | Delayed strategic requests | N/A | N/A | 10 | 10 |
| cavebots | Delayed `78558426317f4d3ba81540ff864e030e`: 10.372s vs 10.000s | N/A | N/A | P01=0.0268, P02=0.0039, P03=0.0311, P04=0.0005, P05=0.0000, P06=0.4767, P07=0.3402, P08=2.0000, P08_processing_duration=0.0010, P09=10.3717, P10=6.3018, P11=6.3329, P12=154.4388, P12_agent_process=109.9397, P12_ppocr_worker_process=154.4388 | 1 |
| cavebots | Delayed `3dcd6adf88934ee6b0ba6687bff43412`: 10.369s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0037, P03=0.0333, P04=0.0022, P05=0.0000, P06=0.5149, P07=0.3353, P08=1.0000, P08_processing_duration=0.0004, P09=10.3691, P10=9.1087, P11=9.1420, P12=160.6234, P12_agent_process=120.2313, P12_ppocr_worker_process=160.6234 | 1 |
| cavebots | Delayed `854c79083c484c27aacc677f286ccb09`: 10.324s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0086, P03=0.0372, P04=0.0003, P05=0.0000, P06=0.4898, P07=0.2866, P08=2.0000, P08_processing_duration=0.0008, P09=10.3243, P10=9.4537, P11=9.4909, P12=158.1075, P12_agent_process=174.9812, P12_ppocr_worker_process=158.1075 | 1 |
| cavebots | Delayed `ace2123494384ea49998a09d8b9ec8af`: 10.224s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0054, P03=0.0326, P04=0.0015, P05=0.0000, P06=0.4063, P07=0.1909, P08=2.0000, P08_processing_duration=0.0005, P09=10.2240, P10=7.2810, P11=7.3136, P12=155.0669, P12_agent_process=169.2366, P12_ppocr_worker_process=155.0669 | 1 |
| cavebots | Delayed `4f3677ec787c4745a3126ad13b26b85c`: 10.190s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0041, P03=0.0309, P04=0.0005, P05=0.0000, P06=0.5106, P07=0.1588, P08=2.0000, P08_processing_duration=0.0009, P09=10.1903, P10=7.8868, P11=7.9177, P12=130.9611, P12_agent_process=143.6909, P12_ppocr_worker_process=130.9611 | 1 |
| cavebots | Delayed `a0a965603cf8491eaab638a269ae9bcb`: 10.128s vs 10.000s | N/A | N/A | P01=0.0282, P02=0.0033, P03=0.0326, P04=0.0003, P05=0.0000, P06=0.6230, P07=0.0934, P08=3.0000, P08_processing_duration=0.0010, P09=10.1280, P10=7.5662, P11=7.5989, P12=139.8982, P12_agent_process=104.9884, P12_ppocr_worker_process=139.8982 | 1 |
| cavebots | Delayed `36d656239c2b4631ac6a513b353b9dfb`: 10.047s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0043, P03=0.0376, P04=0.0012, P05=0.0000, P06=0.1772, P07=0.0091, P08=2.0000, P08_processing_duration=0.0003, P09=10.0472, P10=7.6152, P11=7.6527, P12=185.9740, P12_agent_process=101.0050, P12_ppocr_worker_process=185.9740 | 1 |
| cavebots | Delayed `c4c2feae6cac4f1aa7de6eb3451487d1`: 10.036s vs 10.000s | N/A | N/A | P01=0.0256, P02=0.0065, P03=0.0334, P04=0.0003, P06=0.2308, P07=0.0019, P08=1.0000, P08_processing_duration=0.0003, P09=10.0364, P10=9.0111, P11=9.0445, P12=164.2288, P12_agent_process=113.2239, P12_ppocr_worker_process=164.2288 | 1 |
| cavebots | Delayed `525588ed6efa45748f9d40f8f722d3e2`: 10.035s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0031, P03=0.0337, P04=0.0003, P05=0.0000, P06=0.4988, P07=0.0005, P08=3.0000, P08_processing_duration=0.0005, P09=10.0347, P10=7.7130, P11=7.7467, P12=170.2787, P12_agent_process=117.8565, P12_ppocr_worker_process=170.2787 | 1 |
| cavebots | Delayed `f272865de499472a88e900923892cd3e`: 10.033s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0031, P03=0.0305, P04=0.0002, P05=0.0000, P06=0.5215, P07=0.0006, P08=2.0000, P08_processing_duration=0.0013, P09=10.0327, P10=5.9345, P11=5.9651, P12=164.6628, P12_agent_process=102.9144, P12_ppocr_worker_process=164.6628 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0004 | 0.0017 | 0.0017 | 15 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0006 | 0.0006 | 15 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0021 | 0.0021 | 15 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0001 | 0.0003 | 363 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 12 |
| off_line | Gameplay callback duration (P06) | 0.0928 | 0.1863 | 0.2438 | 363 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0000 | 0.0000 | 15 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 363 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0006 | 0.0063 | 363 |
| off_line | Strategic request interval (P09) | 6.6184 | 9.8086 | 9.8086 | 14 |
| off_line | Strategic inference duration (P10) | 2.0397 | 2.2061 | 2.2061 | 15 |
| off_line | Total strategic request duration (P11) | 2.0408 | 2.2069 | 2.2069 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 125.3137 | 214.0304 | 348.1150 | 708 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.1681 | 132.7619 | 160.9400 | 363 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 170.2870 | 229.4776 | 348.1150 | 345 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2586 | 0 | 2586 | 0 |
| blarglike | 2517 | 0 | 2517 | 0 |
| cavebots | 1287 | 0 | 1287 | 0 |
| off_line | 1811 | 0 | 1811 | 0 |
