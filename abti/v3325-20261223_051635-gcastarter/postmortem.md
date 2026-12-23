# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Low final benchmark result: raw score $40, normalized 0.0642. The first life was productive, reaching $370 by 61.2s, then score reset to $0 by 65.8s; after restart it recovered only to $40. Outcome metrics did not assess any of 73 eligible executions, so individual action effectiveness is largely uncertain. Repeated fire-and-move patterns produced some score increases, but also coincided with stagnation and a large score drop; pixel changes alone cannot establish causality. [score_progression; gameplay_outcome_metrics; input_activity; executions]
Evidence: score_progression, gameplay_outcome_metrics, input_activity, executions

#### Recovery

Start and restart both succeeded; mean start latency was 6.74s and restart latency 3.83s (2/2 confirmed). A score reset from $370 to $0 followed by restart metrics is consistent with a lost-life/game-over recovery, but the exact failure event is unconfirmed: no failure messages were detected and no health-resource deltas were recorded. [start_restart_metrics; score_progression; gameplay_failure_metrics; current_state_metrics]
Evidence: start_restart_metrics, score_progression, gameplay_failure_metrics, current_state_metrics

#### Execution

No script validation or execution failures were counted, but strategic commands were frequently marked pending/unconfirmed and shortened: e.g. 3,000ms requests often ran 200–600ms; one aim request ran 400ms versus 3,000ms. Basic CPU inputs were confirmed. Repeated `w`+fire at a fixed aim point dominated long spans (30 repeats, then 23), while direction/aim variety was limited. This was reliable input delivery for CPU actions but poor adaptation is plausible, not proven. [script_execution; input_activity; strategic_requests]
Evidence: script_execution, input_activity, strategic_requests

#### Strategic LLM

Recommendations were generally on-objective (aim at enemy clusters and fire, with occasional movement/dodging), but often generic, repetitive, or based on stale state: responses took about 5–8s, request-to-response was often ~7s, and source screenshots were unavailable in several requests. Twelve requests yielded 9 responses, 2 HTTP 502 failures, and 1 unanswered request; strategic execution/outcome correlation is absent, so contribution to score is uncertain. [strategic_llm; strategic_requests; recommendation_freshness_metrics; strategic_memory]
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics, strategic_memory

#### OCR

OCR captured the important instructions: WASD/arrows to move, mouse to aim/fire, and bounty for opposing ships; the opening screenshot confirms the Play control and instructions. However, 2,346 OCR message regions were awaiting strategic assessment, with zero classified failure messages. Score/lives readings were sometimes garbled, and the strategic notes contain contradictory score/life estimates, reducing confidence in state interpretation. [representative_ocr_messages; gameplay_failure_metrics; strategic_memory]
Evidence: representative_ocr_messages, gameplay_failure_metrics, strategic_memory

#### Memory

Useful retained memory included core controls, score objective, enemy/obstacle descriptions, and the general tactic of aiming at enemies while firing. Memory did not reliably retain calibrated state: score and life estimates conflict across notes, and advice to target particular clusters was not reliably refreshed against newer screenshots. [strategic_memory; representative_ocr_messages]
Evidence: strategic_memory, representative_ocr_messages

#### Prioritized recommendations

1. Prevent the catastrophic score/life collapse: add reliable life/terminal-state tracking and immediately change movement/aim when danger rises; verify whether the reset indicates death before attributing cause. Avoid repeating a fixed trajectory when progress stalls. (evidence: score_progression, current_state_metrics, gameplay_failure_metrics, input_activity)
2. Use short, confirmed action windows and re-observe after each: strategic 1.5–3s requests were commonly truncated to 0.2–0.6s and left pending/unconfirmed. Choose the next aim point from the latest visible enemy cluster rather than stale coordinates. (evidence: script_execution, strategic_requests, recommendation_freshness_metrics)
3. Replace repeated fixed `w`+fire with measured target selection and movement variation. Keep firing, but compare score/lives before and after each short action; current outcome coverage is zero assessed despite some score-change data. (evidence: input_activity, gameplay_outcome_metrics, score_progression)
4. Improve state extraction and memory consistency for score, lives, and lifecycle; treat low-confidence OCR as unknown and reconcile it with deterministic score/lifecycle traces before issuing tactics. (evidence: gameplay_failure_metrics, strategic_memory, current_state_metrics)

### blarglike

**Status:** complete

#### Gameplay

Very low outcome: raw score 2 (normalized 0.0011). The run reached Floor 2 but retained only 1 nutrient; battery reached 0, so further progress stopped. Only 5 positive versus 78 negative battery changes were recorded. Outcome attribution is incomplete: 0/100 executions assessed, so action-level effectiveness cannot be confidently classified. Early battery gains do occur, but the route later spends many moves without increasing nutrients or score. [gga-1:blarglike:1992, gga-1:blarglike:484]
Evidence: gga-1:blarglike:1992, gga-1:blarglike:484, gga-1:blarglike:452

#### Recovery

Start and restart were both confirmed. Start averaged 2.34 s; restart averaged 8.29 s, a costly delay relative to the battery-limited game. The R restart input was physically completed, but the trace does not establish that recovery improved the final score. [evidence: start/restart metrics; 6af6aeec8ff94bf09cee636c0a9158a0; d626d69cd4d34d3e8c5fb43f710935b2]
Evidence: 6af6aeec8ff94bf09cee636c0a9158a0, d626d69cd4d34d3e8c5fb43f710935b2

#### Execution

Input delivery was reliable (108/108 verified steps completed; no validation or execution failures). The main weakness appears to be action choice rather than delivery: lengthy repeated directional sequences and diagonal multi-key inputs occurred, while the game specifies one grid step per arrow press and ignores presses during animation. Correlated resource records show some multi-key sequences spending battery without nutrient gain (e.g. e2751e9b9ceb4c2dae931794d54c8bfd and 0c85fcbac4f14caba18da9946e03139f). Repeated-key candidates require visual-result checking; pixel changes alone do not prove movement or value. [evidence: verified-step counts; execution records]
Evidence: e2751e9b9ceb4c2dae931794d54c8bfd, 0c85fcbac4f14caba18da9946e03139f, gga-1:blarglike:484

#### Strategic LLM

Strategic calls were valid but slow: 16 requests, 15 responses, mean latency 6.73 s, with 12 delayed requests. Recommendations repeatedly described nearby resources/stairs and the score formula, but often repeated generic cardinal options instead of a short, verified route; later suggestions persisted despite low battery and stale source observations. One route did reach Floor 2 (score rose to 2), but nutrient count remained 1, so contribution was limited and cannot be attributed to individual recommendations with confidence. [13bbfb24a15e4b73bea7b6be7f97b476, 0edfe1bbd71d48ff827781dac8418415, f21a99c214ff4a9c8fef908450737b60]
Evidence: 13bbfb24a15e4b73bea7b6be7f97b476, 0edfe1bbd71d48ff827781dac8418415, f21a99c214ff4a9c8fef908450737b60

#### OCR

OCR captured useful HUD states, including Battery 0/50 and Nutrients 1, and terminal text indicating restart; final state is corroborated by score 2 and zero battery. However, 2,333 OCR regions were unclassified/awaiting strategic assessment and none was strategically classified as a failure message. OCR text like “Ooof” is ambiguous, so do not treat it alone as a confirmed failure instruction. [gga-1:blarglike:484, gga-1:blarglike:1992]
Evidence: gga-1:blarglike:484, gga-1:blarglike:1992

#### Memory

Memory retained the important objective, score formula, and battery constraint. Its practical utility was weak: later findings repeatedly misidentified or inconsistently located flowers, batteries, and stairs, and repeated stale “collect battery then stairs” guidance while the trace showed low battery and no nutrient increase. Exact map/object locations and pickup effects remain uncertain from this evidence; memory should distinguish confirmed state from visual hypotheses. [ae5f1cd98e66489b92731e7b4ff4511a, 0edfe1bbd71d48ff827781dac8418415, f21a99c214ff4a9c8fef908450737b60]
Evidence: ae5f1cd98e66489b92731e7b4ff4511a, 0edfe1bbd71d48ff827781dac8418415, f21a99c214ff4a9c8fef908450737b60

#### Prioritized recommendations

1. Replace exploratory/repetitive movement with a fresh-state route planner: identify and verify the nearest nutrient, battery, and stairs; spend moves only on a confirmed pickup or route objective, and descend before battery is exhausted. Optimize nutrients × floor rather than battery collection alone. (evidence: gga-1:blarglike:1992, gga-1:blarglike:484, gga-1:blarglike:452)
2. Use single-direction one-step actions and wait for each animation/result before the next input; avoid simultaneous arrow keys and repeated long runs without checking HUD/resource state. (evidence: 0c85fcbac4f14caba18da9946e03139f, e2751e9b9ceb4c2dae931794d54c8bfd, gga-1:blarglike:1992)
3. Reduce strategic latency and stale-plan execution: request concise recommendations, cancel/replan when state changes, and prioritize a short actionable sequence over generic four-direction options. (evidence: 0edfe1bbd71d48ff827781dac8418415, f21a99c214ff4a9c8fef908450737b60)
4. Improve OCR/state classification for HUD and terminal instructions, and assess the large unclassified OCR backlog so battery depletion and restart prompts trigger correctly. (evidence: gga-1:blarglike:484, gga-1:blarglike:1992)
5. Shorten restart handling and confirm the new run is active immediately after R; restart averaged 8.29 s versus 2.34 s to start. (evidence: d626d69cd4d34d3e8c5fb43f710935b2, 6af6aeec8ff94bf09cee636c0a9158a0)

### cavebots

**Status:** complete

#### Gameplay

Score was 99/600 (normalized 0.165) in a single 100-second episode, with no recorded victory. The run spent much of its time probing digs and moving/scrolling instead of establishing generators, turrets, or bot production; Iron and Stone remained at 0 in sampled state, so construction was not evidenced. Early repeated clicks at fixed positions and later repeated dig attempts yielded multiple “can’t dig here”/“Unreachable block” messages. The game objective and score make early infrastructure and survival or a base win the highest-value path. Effective versus ineffective actions cannot be fully assigned: 0/83 eligible executions were assessed, though trace records show some Energy increases and repeated error text. Pixel changes alone do not establish action success.
Evidence: gga-1:cavebots:96, gga-1:cavebots:296, gga-1:cavebots:516, gga-1:cavebots:732, gga-1:cavebots:1988, health-step-336

#### Recovery

No start or restart was recorded (start_count 0, restart_count 0); the trace stayed in one active episode and does not establish that PLAY was successfully opened or that recovery was attempted. Thus start/restart effectiveness is unknown, not demonstrated as a failure. There is no measured defeat/restart opportunity.
Evidence: gga-1:cavebots:4, gga-1:cavebots:1988

#### Execution

Physical input execution was generally reliable: 86 completed and confirmed, 1 unverified, with no validation or execution failures. However, the action policy often repeated fixed-position clicks (20, 17, and 8-action clusters) despite persistent failure text, and repeated 500-ms camera scrolls consumed time. One idle interval of 1.6 s was flagged for review. These are ineffective-looking patterns, but per-action outcomes remain unassessed; only the explicit OCR failure text supports failed digging at those moments.
Evidence: 01f9901b44e1464ba71c89d82c579161, a2d6d259c0b243d59512dc8c5034f0ab, gga-1:cavebots:96, gga-1:cavebots:732, gga-1:cavebots:1988

#### Strategic LLM

The strategic model returned 11 of 12 requests, with one unanswered and ~7.1 s mean latency; recommendation-to-execution delay was ~9.7 s median overall, reaching ~18.9 s. Advice repeatedly proposed plausible dig/move actions but relied on stale or uncertain spatial context (4 stale, 14 uncertain; none classified as having an applicable source frame). A useful finding was recognizing repeated unreachable/failed digging and the need to target accessible adjacent blocks. It did not translate that diagnosis into verified resource acquisition or construction; some later recommendations continued digging despite repeated failure messages. Overall recommendation contribution to score is uncertain because action outcome assessments are absent.
Evidence: 10e2d22c0f5e4aa08b993ded9760256b, 747131e622cd47798cbd1c80bdcb572a, 48d51a0cf70d4f9db141c60b5c64f071, e834b8f849f04010ac3df1905e566b32, ecf6e7db2b1549a0a3778b24ee955413

#### OCR

OCR repeatedly captured actionable messages: “Unreachable block,” “Error: can’t dig here,” and the contextual hint “>> RMB to move here”; the latter appears alongside “Forest area.” This should have driven a stop-and-relocalize response rather than repeated fixed-coordinate attempts. OCR volume is high (1,683 regions), but zero messages were strategically classified and all await assessment, so no broader message interpretation is established. No detected failure-message record was stored despite recognized failure text.
Evidence: gga-1:cavebots:96, gga-1:cavebots:516, gga-1:cavebots:532, gga-1:cavebots:1468, gga-1:cavebots:1988

#### Memory

Retained strategic memory correctly recorded the repeated dig errors/unreachable tooltip and the need for adjacent reachable targets, and preserved the basic resource state. It was not effectively updated: later findings again hypothesized that the Core was surrounded or that moving it to forest was required, while execution history did not show verified Iron/Stone gains or building. Memory claims about Core coordinates, tunnel geometry, and causes of failed digs remain hypotheses and should not be treated as confirmed; several findings were truncated in the trace.
Evidence: 747131e622cd47798cbd1c80bdcb572a, 10e2d22c0f5e4aa08b993ded9760256b, 4d68e253eb9a4da1bbc91e3b62916083, 48d51a0cf70d4f9db141c60b5c64f071, 9f157f0f165f49dd98c9c415cd2fb568

#### Prioritized recommendations

1. Add an immediate error-driven recovery loop: on “can’t dig here” or “Unreachable block,” stop repeating that coordinate, inspect current frame/tooltip, identify a reachable adjacent target, and verify the result before further digging. (evidence: gga-1:cavebots:96, gga-1:cavebots:296, gga-1:cavebots:732, gga-1:cavebots:1988)
2. Replace stale coordinate batches with short, current-frame action sequences. Reobserve after camera scrolls or Core movement; use the “RMB to move here” hint only after confirming the target and then verify whether the Core moved. (evidence: gga-1:cavebots:516, gga-1:cavebots:1468, 48d51a0cf70d4f9db141c60b5c64f071, ecf6e7db2b1549a0a3778b24ee955413)
3. After finding a successful dig/resource path, prioritize the game’s stated score route: build generators, then defensive turrets and bot factories, and progress toward the mutant base; avoid spending most of the episode on camera movement or repeated failed clicks. (evidence: health-step-336, gga-1:cavebots:1412, gga-1:cavebots:1988)
4. Improve strategic latency and memory discipline: shorten deliberation where possible, carry forward verified outcomes rather than speculative map interpretations, and ensure OCR failure messages are classified and fed back into the next recommendation. (evidence: 747131e622cd47798cbd1c80bdcb572a, 10e2d22c0f5e4aa08b993ded9760256b, ecf6e7db2b1549a0a3778b24ee955413, gga-1:cavebots:1988)

### off_line

**Status:** complete

#### Gameplay

Very low normalized score (0.0397; raw 21). The player repeatedly left the green line and died, then restarted; the 31-point high score was not retained as the final run score. The trace shows 13 restarts, repeated fixed-direction sequences, and long stretches without input. These patterns coincide with score stalls/resets, but individual action effects are unassessed; pixel changes alone do not establish causality.
Evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:828, gga-1:off_line:892, gga-1:off_line:1304, gga-1:off_line:1460, gga-1:off_line:1964, gga-1:off_line:1980, health-step-51, health-step-66, health-step-356, stop-final

#### Recovery

Initial start was quick (0.80s). Fourteen restart opportunities were confirmed and one remained unconfirmed; restart latency averaged 3.68s and rose to 10.13s on the final confirmed restart. Recovery worked repeatedly, but frequent deaths and slower late restarts consumed time. Space is the documented start/restart control; directional-key starts also appear in trace, with their effectiveness uncertain.
Evidence: a1ec2d4026d74e178561ab1fab9a333e, 0b50d72a63cc4882af121e75507f049f, f18502c55d8b4adb820b5ba3af5d94b9, 98fefcc7594d4ed8af7b280e5e9aa79a, gga-1:off_line:1980

#### Execution

No script validation or execution failures; 185 steps completed and one was unverified. This is execution reliability, not gameplay effectiveness: no executions were outcome-assessed. Repeated 5–9-action runs held the same direction for roughly 1.6–8.6s, and two no-input intervals required review. Score-making versus damaging effects remain uncertain without correlated outcome evidence.
Evidence: step_status_counts, gameplay_outcome_metrics, input_activity, gga-1:off_line:212, gga-1:off_line:828

#### Strategic LLM

17 requests yielded 12 responses, no reported failures/timeouts, and one unanswered request; mean response latency was 1.48s. Late advice correctly identified staying on the line and avoiding orange squares, but proposed four cardinal moves rather than a coordinated line-following policy. It came from a screenshot at 95.2s; execution began 2.3–3.1s later, leaving little opportunity to improve the result. Its score contribution is unproven.
Evidence: strategic_llm, recommendation_freshness_metrics, f197ebe0a6b742549985d2bccdbe9538, gga-1:off_line:1904, gga-1:off_line:1964, gga-1:off_line:1980

#### OCR

OCR repeatedly captured the key mechanics: remain on the green line, avoid orange squares, collect blue healing squares, and score time on the line. These instructions were not strategically classified (0 of 1,839); many repeated screen-text reads are not new instructions. No failure messages were detected, so exact death causes beyond the game rules are uncertain.
Evidence: gameplay_failure_metrics, gga-1:off_line:4, gga-1:off_line:1992

#### Memory

No earlier findings were available to the strategic request. The one valid late memory summarized mechanics and a plausible spatial state, but it was not retained as durable learning in the supplied evidence; whether the recommendation altered play is uncertain.
Evidence: f197ebe0a6b742549985d2bccdbe9538, gga-1:off_line:1904

#### Prioritized recommendations

1. Replace long repeated cardinal/diagonal holds with short, closed-loop steering: re-observe frequently and prioritize keeping the player aligned with the green line; avoid hazards over pursuing blue squares unless safely reachable. This targets the main score limiter, while the exact best steering cadence needs testing. (evidence: gga-1:off_line:4, input_activity, health-step-51, health-step-66, health-step-356, gga-1:off_line:212)
2. Treat score drops or restart-screen evidence as recovery triggers, then restart promptly with Space and resume line tracking; reduce late restart delay and avoid spending several seconds on unverified movement after death. (evidence: start_restart_metrics, f18502c55d8b4adb820b5ba3af5d94b9, gga-1:off_line:1980)
3. Improve outcome instrumentation/assessment so score, health, and before-after visual evidence can distinguish useful from harmful action patterns. Current eligible execution assessment is 0%, so do not label any direction as effective or ineffective from this run alone. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, score_progression)
4. Have strategic recommendations use the newest available frame and provide a concrete line-relative target/action sequence rather than generic cardinal scripts; assess whether it arrives early enough to matter. (evidence: recommendation_freshness_metrics, f197ebe0a6b742549985d2bccdbe9538, gga-1:off_line:1904)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is too weak for gameplay decisions: assessed executions are 0/73 for Asteroid Capitalist, 0/100 for Blarglike, 0/83 for CaveBots, and 0/185 for Off Line. Physical input completion is not evidence of gameplay success; prioritize reliable before/after score, resource, health, and terminal-state attribution. [gameplay_outcome_metrics; script_execution_counts]
- OCR and failure handling are not integrated: thousands of OCR regions per game await strategic assessment, while detected failure-message counts are zero—even where CaveBots OCR records “can't dig here” and Off Line OCR records explicit survival rules. Deduplicate persistent HUD text and classify actionable events. [failure_messages_and_repeated_actions; gameplay_failure_metrics]
- Strategic planning is often too slow or stale for the action cadence: responses typically take seconds, then queued actions execute over several seconds; CaveBots and Blarglike recommendations can be stale/uncertain, and long batches proceed without fresh state. Favor compact, state-triggered decisions and re-observation. [strategic_request_counts; recommendation_freshness]
- Script libraries accumulate near-duplicate variants instead of a small reusable set: especially Asteroid Capitalist (47 registered scripts) and CaveBots (41), with many one-off aim/coordinate variants. Consolidate by parameterizing direction/target/duration and preserve only verified game-specific behaviors. [script_changes]

### Game-specific problems

- Asteroid Capitalist: score reached $370 at 61.2s, then reset to $0 by 65.8s; final was $40 (0.0642 normalized). Restart succeeded, but death cause is not confirmed. Long repeated `w`+fire and narrow aim variation are poor adaptation candidates, not proven causes. Strategic commands were often pending/unconfirmed and truncated relative to requested duration. [score_progression; lifecycle_and_recovery; script_execution_counts]
- Blarglike: final score 2 (0.0011 normalized), battery 0/50 and nutrients 1. The run reached Floor 2 but made little further progress; reliable inputs did not translate into verified resource gains. Long or diagonal input sequences conflict with the one-step-per-arrow/animation constraint reported in the assessment. [benchmark_score; latest_state; script_execution_counts]
- CaveBots: score 99/600 (0.165 normalized), with no evidenced construction or win; sampled Stone/Iron remained at zero and repeated invalid-dig text went unhandled. Spatial recommendations were frequently uncertain/stale, and repeated fixed-coordinate digging plus camera scrolling displaced resource/build progression. [benchmark_score; gameplay assessment; failure_messages_and_repeated_actions; recommendation_freshness]
- Off Line: final raw score 21 (0.0397 normalized), despite a 31-point peak; 13 restarts, one unconfirmed late restart, and restart latency up to 10.13s. The game explicitly says score is time on the green line, avoid orange hazards, and collect blue healing squares; play instead used repeated direction holds and did not sustain line time. [score_progression; lifecycle_and_recovery; OCR instructions]

### Transferable gameplay knowledge

- Use score/resource deltas as the deciding signal, not pixel change or completed input status; where outcomes are not measured, label action efficacy unknown. [measurement_coverage; script_execution_counts]
- Refresh the observation after meaningful state changes and before spatial actions. Avoid long action batches from stale frames; cancel/replan when health, battery, score, camera position, or target accessibility changes. [recommendation_freshness; gameplay assessments]
- Make explicit instructions and HUD constraints actionable: event-classify repeated rules, errors, resource depletion, and restart prompts, and distinguish persistent text from new events. [representative_ocr_messages; failure_messages_and_repeated_actions]
- Build strategy around each game's score function: survival/line time in Off Line, nutrients multiplied by floor in Blarglike, infrastructure/progression in CaveBots, and bounty-producing target engagement in Asteroid Capitalist. These objectives are not interchangeable. [game assessments; score_progression]

### Script consolidation decisions

- Asteroid Capitalist: collapse the many aim/fire and move/fire coordinate variants into parameterized aim target, movement direction, and short duration controls. Retain firing as a candidate baseline, but require outcome evidence before designating a preferred aim point or movement pattern. [script_changes; script_execution_counts]
- Blarglike and Off Line: standardize cardinal movement primitives with explicit short-step semantics and a separate wait/reobserve loop. Do not consolidate diagonal multi-key inputs into routine movement because the assessments identify animation/step ambiguity. [script_changes; gameplay assessments]
- CaveBots: keep distinct primitives for validated dig, move-Core, and scroll actions, but remove one-off coordinate scripts unless tied to a fresh frame and verified result. Convert coordinates into current-frame targets rather than reusable fixed positions. [script_changes; recommendation_freshness]
- Across games: retain shared execution/verification plumbing, not shared game policies. Normalize key/button delivery and result capture, while keeping each game’s objective, action cadence, and recovery logic separate. [verified_steps; game assessments]

### Prioritized recommendations

- 1. Fix outcome instrumentation and feedback first: assess action-associated score/resource/health changes and terminal transitions, and use those results to stop harmful loops. This is the strongest cross-game blocker to evidence-based score improvement. [gameplay_outcome_metrics; measurement_coverage]
- 2. Add fast event-driven recovery and replan triggers: CaveBots invalid-dig errors must force relocalization; Blarglike low battery must trigger a verified resource/stair route; Off Line score/health collapse must trigger restart and line reacquisition; Asteroid score reset must trigger life-state confirmation and tactical reset. [gameplay assessments; latest_state; OCR messages]
- 3. Replace stale long batches with short closed-loop actions and immediate state checks. This should improve Blarglike step validity, CaveBots spatial accuracy, Off Line line tracking, and Asteroid target adaptation without assuming any particular action is effective. [recommendation_freshness; script_execution_counts]
- 4. Prioritize game-specific score routes: Off Line, stay on the green line and avoid orange hazards; Blarglike, plan nutrient collection and descent before battery depletion; CaveBots, stop failed digging and transition to accessible resource acquisition and infrastructure; Asteroid Capitalist, target visible enemy clusters while monitoring life/score state. [game assessments; OCR instructions]
- 5. Consolidate script registries and reduce strategic overhead after the feedback loop is in place. Keep parameterized primitives, shorten deliberation where it delays control, and test changes against normalized score rather than script count or pixel activity. [script_changes; strategic_request_counts; benchmark_score]

## Deterministic evidence and metrics

## asteroid_capitalist — v3325-20261223_051635-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2346; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2346.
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

- Average findings length: 91.8 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3325-20261223_051635-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 84 change(s) across Battery: 5 increased and 78 decreased; maximum values changed in 0 reading(s); 84 change(s) overlap verified script executions. Progress attribution: 0 passive, 78 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2333; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2333.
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

- Average findings length: 89.6 words across 14 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3325-20261223_051635-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 4 action-associated, and 5 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1683; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1683.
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

- Average findings length: 99.2 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3325-20261223_051635-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1839; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1839.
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

- Average findings length: 82.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 6.74s | 3.83s | 5.28s | 2 | 0 |
| blarglike | 2.34s | 8.29s | 5.31s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 3.68s | 3.47s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 189 | 130 | 0 | 0 | 0 |
| blarglike | 221 | 135 | 345 | 0 | 0 |
| cavebots | 197 | 0 | 173 | 0 | 0 |
| off_line | 371 | 6 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/73 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/100 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/83 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/118 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 80/88 (90.9%) | 73/88 (83.0%) | 58/88 (65.9%) | 0/88 (0.0%) | 0/88 (0.0%) | 27/88 (30.7%) |
| blarglike | 108/109 (99.1%) | 100/109 (91.7%) | 66/109 (60.6%) | 0/109 (0.0%) | 95/109 (87.2%) | 47/109 (43.1%) |
| cavebots | 86/86 (100.0%) | 83/86 (96.5%) | 0/86 (0.0%) | 74/86 (86.0%) | 0/86 (0.0%) | 48/86 (55.8%) |
| off_line | 178/185 (96.2%) | 118/185 (63.8%) | 3/185 (1.6%) | 0/185 (0.0%) | 0/185 (0.0%) | 181/185 (97.8%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 73 | 0 | 0 | 0 | 0 | 0 | 0/73 |
| blarglike | 100 | 0 | 0 | 0 | 0 | 0 | 0/100 |
| cavebots | 83 | 0 | 0 | 0 | 0 | 0 | 0/83 |
| off_line | 118 | 0 | 0 | 0 | 0 | 0 | 0/118 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 31 | 8.62s / 9.43s | 5.29s / 9.81s | 13.87s / 18.53s | N/A |
| cavebots | 24 | 8.76s / 9.69s | 1.33s / 10.06s | 9.70s / 18.92s | N/A |
| off_line | 3 | 2.31s / 2.31s | 0.40s / 0.82s | 2.71s / 3.13s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 4 | 14 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0272 | 0.0328 | 0.0328 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0030 | 0.0064 | 0.0064 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0309 | 0.0354 | 0.0354 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0009 | 0.0041 | 189 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2311 | 0.4172 | 0.6845 | 189 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0462 | 0.2046 | 0.2046 | 12 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 189 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0023 | 0.0056 | 189 |
| asteroid_capitalist | Strategic request interval (P09) | 10.1230 | 10.2361 | 10.2361 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.7389 | 8.3894 | 8.3894 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.7699 | 8.4184 | 8.4184 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 127.1930 | 170.4100 | 275.1285 | 358 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.1463 | 136.2528 | 246.8706 | 189 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 146.7298 | 184.6818 | 275.1285 | 169 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 8 | 8 |
| asteroid_capitalist | Delayed `0326caeaa96c4f1bb3b15e5b1d382447`: 10.236s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0030, P03=0.0309, P04=0.0002, P05=0.0000, P06=0.3510, P07=0.2046, P08=2.0000, P08_processing_duration=0.0003, P09=10.2361, P10=7.6515, P11=7.6824, P12=206.8693, P12_agent_process=125.6452, P12_ppocr_worker_process=206.8693 | 1 |
| asteroid_capitalist | Delayed `d1f6436c486740b6814a62f66130479b`: 10.206s vs 10.000s | N/A | N/A | P01=0.0232, P02=0.0030, P03=0.0265, P04=0.0003, P06=0.2277, P07=0.1785, P08=3.0000, P08_processing_duration=0.0005, P09=10.2056, P12=140.2299, P12_agent_process=136.2528, P12_ppocr_worker_process=140.2299 | 1 |
| asteroid_capitalist | Delayed `1a5037cefa2c4466a76e15c41e041829`: 10.198s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0034, P03=0.0320, P04=0.0003, P05=0.0000, P06=0.2413, P07=0.1651, P08=4.0000, P08_processing_duration=0.0005, P09=10.1977, P10=7.7875, P11=7.8195, P12=275.1285, P12_agent_process=100.3570, P12_ppocr_worker_process=275.1285 | 1 |
| asteroid_capitalist | Delayed `2c84dc2d6da24b4b8781765dbe8eb330`: 10.163s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0028, P03=0.0309, P04=0.0003, P05=0.0000, P06=0.2311, P07=0.1321, P08=3.0000, P08_processing_duration=0.0006, P09=10.1635, P10=7.8931, P11=7.9240, P12=139.7369, P12_agent_process=100.4332, P12_ppocr_worker_process=139.7369 | 1 |
| asteroid_capitalist | Delayed `7647cf26ceda4710a5bc7722f68950c4`: 10.139s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0034, P03=0.0321, P04=0.0003, P05=0.0000, P06=0.2869, P07=0.1066, P08=2.0000, P08_processing_duration=0.0005, P09=10.1391, P10=7.8184, P11=7.8505, P12=131.2405, P12_agent_process=100.4087, P12_ppocr_worker_process=131.2405 | 1 |
| asteroid_capitalist | Delayed `b8bf558139b14168b0af12ad535bcb01`: 10.123s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0032, P03=0.0309, P04=0.0004, P05=0.0000, P06=0.1297, P07=0.0914, P08=3.0000, P08_processing_duration=0.0009, P09=10.1230, P10=8.2358, P11=8.2667, P12=211.8685, P12_agent_process=101.6820, P12_ppocr_worker_process=211.8685 | 1 |
| asteroid_capitalist | Delayed `a4db7b7b740f460daf8fd437c3cfe2aa`: 10.034s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0033, P03=0.0317, P04=0.0002, P05=0.0000, P06=0.1579, P07=0.0006, P08=2.0000, P08_processing_duration=0.0008, P09=10.0340, P10=6.0603, P11=6.0920, P12=167.5710, P12_agent_process=101.1670, P12_ppocr_worker_process=167.5710 | 1 |
| asteroid_capitalist | Delayed `d9b0abf37a6844c2a6bbbf71731e17dc`: 10.032s vs 10.000s | N/A | N/A | P01=0.0243, P02=0.0064, P03=0.0310, P04=0.0002, P05=0.0000, P06=0.1347, P07=0.0009, P08=4.0000, P08_processing_duration=0.0005, P09=10.0323, P10=7.7389, P11=7.7699, P12=135.5259, P12_agent_process=100.2305, P12_ppocr_worker_process=135.5259 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0328 | 0.0359 | 0.0359 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0032 | 0.0045 | 0.0045 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0358 | 0.4775 | 0.4775 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0029 | 221 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 15 |
| blarglike | Gameplay callback duration (P06) | 0.2391 | 0.7822 | 0.8798 | 221 |
| blarglike | Event loop scheduling delay (P07) | 0.0016 | 0.4092 | 0.4092 | 16 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 221 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0021 | 0.0031 | 221 |
| blarglike | Strategic request interval (P09) | 10.0417 | 10.4794 | 10.4794 | 15 |
| blarglike | Strategic inference duration (P10) | 7.2380 | 7.9048 | 7.9048 | 16 |
| blarglike | Total strategic request duration (P11) | 7.2734 | 7.9407 | 7.9407 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 141.1468 | 190.3737 | 329.7920 | 428 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.5809 | 163.7744 | 288.1083 | 221 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 164.5630 | 193.0622 | 329.7920 | 207 |
| blarglike | Delayed strategic requests | N/A | N/A | 12 | 12 |
| blarglike | Delayed `0edfe1bbd71d48ff827781dac8418415`: 10.479s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0032, P03=0.4775, P04=0.0003, P05=0.0000, P06=0.4889, P07=0.0014, P08=2.0000, P08_processing_duration=0.0001, P09=10.4794, P10=7.3584, P11=7.8359, P12=171.1237, P12_agent_process=163.7744, P12_ppocr_worker_process=171.1237 | 1 |
| blarglike | Delayed `4902bd4c981643408544e0f0cd5de05d`: 10.449s vs 10.000s | N/A | N/A | P01=0.0346, P02=0.0037, P03=0.0386, P04=0.0003, P05=0.0000, P06=0.4175, P07=0.4092, P08=4.0000, P08_processing_duration=0.0014, P09=10.4485, P10=7.0946, P11=7.1332, P12=173.5825, P12_agent_process=120.7753, P12_ppocr_worker_process=173.5825 | 1 |
| blarglike | Delayed `0c3770f87aaa4c27a2fb247bb55dd3a7`: 10.383s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0036, P03=0.0343, P04=0.0004, P05=0.0000, P06=0.4835, P07=0.3480, P08=2.0000, P08_processing_duration=0.0013, P09=10.3828, P10=7.3913, P11=7.4256, P12=192.5039, P12_agent_process=109.9317, P12_ppocr_worker_process=192.5039 | 1 |
| blarglike | Delayed `4dd41ec785694133b7a73eda59720b4c`: 10.333s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0028, P03=0.0344, P04=0.0003, P05=0.0000, P06=0.4829, P07=0.2982, P08=2.0000, P08_processing_duration=0.0002, P09=10.3329, P10=7.3126, P11=7.3469, P12=149.4483, P12_agent_process=100.4227, P12_ppocr_worker_process=149.4483 | 1 |
| blarglike | Delayed `754668c8261f418c9c7817be8f05f388`: 10.324s vs 10.000s | N/A | N/A | P01=0.0359, P02=0.0036, P03=0.0398, P04=0.0003, P05=0.0000, P06=0.4732, P07=0.2842, P08=2.0000, P08_processing_duration=0.0002, P09=10.3245, P10=7.4708, P11=7.5106, P12=193.0622, P12_agent_process=164.5029, P12_ppocr_worker_process=193.0622 | 1 |
| blarglike | Delayed `cbc5372f48784f6d95f214b5233dabab`: 10.228s vs 10.000s | N/A | N/A | P01=0.0330, P02=0.0033, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.3255, P07=0.1891, P08=1.0000, P08_processing_duration=0.0001, P09=10.2282, P10=5.7512, P11=5.7888, P12=175.7865, P12_agent_process=100.5030, P12_ppocr_worker_process=175.7865 | 1 |
| blarglike | Delayed `dd6cdad8b8504e44922e954f548fca7e`: 10.043s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0045, P03=0.0404, P04=0.0008, P05=0.0000, P06=0.1295, P07=0.0018, P08=2.0000, P08_processing_duration=0.0003, P09=10.0426, P10=5.5412, P11=5.5816, P12=165.3007, P12_agent_process=101.1952, P12_ppocr_worker_process=165.3007 | 1 |
| blarglike | Delayed `f21a99c214ff4a9c8fef908450737b60`: 10.042s vs 10.000s | N/A | N/A | P01=0.0343, P02=0.0044, P03=0.0390, P04=0.0003, P05=0.0000, P06=0.2484, P07=0.0020, P08=1.0000, P08_processing_duration=0.0003, P09=10.0417, P10=7.4138, P11=7.4529, P12=163.5359, P12_agent_process=126.0545, P12_ppocr_worker_process=163.5359 | 1 |
| blarglike | Delayed `9855be4343b24070ab740a50bf0daec7`: 10.038s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0031, P03=0.0345, P04=0.0004, P05=0.0000, P06=0.4774, P07=0.0023, P08=2.0000, P08_processing_duration=0.0002, P09=10.0381, P10=7.3344, P11=7.3689, P12=171.7078, P12_agent_process=110.7367, P12_ppocr_worker_process=171.7078 | 1 |
| blarglike | Delayed `13bbfb24a15e4b73bea7b6be7f97b476`: 10.038s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0028, P03=0.0364, P04=0.0003, P05=0.0000, P06=0.0413, P07=0.0011, P08=2.0000, P08_processing_duration=0.0009, P09=10.0381, P10=7.1634, P11=7.1998, P12=171.8868, P12_agent_process=103.5661, P12_ppocr_worker_process=171.8868 | 1 |
| blarglike | Delayed `d8c1ed4cfeb24a47aeea5e95c1ca85ce`: 10.037s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0033, P03=0.0357, P04=0.0003, P05=0.0000, P06=0.4733, P07=0.0012, P08=2.0000, P08_processing_duration=0.0016, P09=10.0374, P10=7.4111, P11=7.4468, P12=165.1420, P12_agent_process=100.1179, P12_ppocr_worker_process=165.1420 | 1 |
| blarglike | Delayed `0f82fc9aa3af4db287f888145a90184d`: 10.037s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0031, P03=0.0360, P04=0.0002, P05=0.0000, P06=0.4799, P07=0.0008, P08=2.0000, P08_processing_duration=0.0004, P09=10.0372, P10=7.9048, P11=7.9407, P12=176.0964, P12_agent_process=109.5932, P12_ppocr_worker_process=176.0964 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0286 | 0.0342 | 0.0342 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0056 | 0.0069 | 0.0069 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0351 | 0.5394 | 0.5394 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0019 | 0.0053 | 197 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1430 | 0.7727 | 0.9480 | 197 |
| cavebots | Event loop scheduling delay (P07) | 0.0012 | 0.2422 | 0.2422 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 197 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0018 | 0.0043 | 197 |
| cavebots | Strategic request interval (P09) | 10.0378 | 10.5404 | 10.5404 | 11 |
| cavebots | Strategic inference duration (P10) | 7.7812 | 8.2580 | 8.2580 | 11 |
| cavebots | Total strategic request duration (P11) | 7.8124 | 8.4826 | 8.4826 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 142.9283 | 189.2149 | 206.0855 | 372 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.4185 | 196.7638 | 200.7268 | 197 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 156.1997 | 186.6742 | 206.0855 | 175 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `ecf6e7db2b1549a0a3778b24ee955413`: 10.540s vs 10.000s | N/A | N/A | P01=0.0252, P02=0.0062, P03=0.5394, P04=0.0015, P05=0.0000, P06=0.1090, P07=0.0005, P08=2.0000, P08_processing_duration=0.0004, P09=10.5404, P10=7.9432, P11=8.4826, P12=171.1221, P12_agent_process=114.5014, P12_ppocr_worker_process=171.1221 | 1 |
| cavebots | Delayed `8238a8e4a35a402987af7a0b73f4638a`: 10.279s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0063, P03=0.0357, P04=0.0009, P05=0.0000, P06=0.4915, P07=0.2422, P08=3.0000, P08_processing_duration=0.0005, P09=10.2786, P10=8.2580, P11=8.2937, P12=206.0855, P12_agent_process=104.0130, P12_ppocr_worker_process=206.0855 | 1 |
| cavebots | Delayed `814cd64e407144419e38ee3af3c9cb33`: 10.209s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0034, P03=0.0352, P04=0.0009, P05=0.0000, P06=0.4808, P07=0.1738, P08=3.0000, P08_processing_duration=0.0004, P09=10.2095, P10=8.2509, P11=8.2860, P12=160.7675, P12_agent_process=116.4640, P12_ppocr_worker_process=160.7675 | 1 |
| cavebots | Delayed `48d51a0cf70d4f9db141c60b5c64f071`: 10.202s vs 10.000s | N/A | N/A | P01=0.0323, P02=0.0051, P03=0.0379, P04=0.0009, P05=0.0000, P06=0.4793, P07=0.1638, P08=2.0000, P08_processing_duration=0.0007, P09=10.2023, P10=6.1168, P11=6.1547, P12=160.7953, P12_agent_process=103.6653, P12_ppocr_worker_process=160.7953 | 1 |
| cavebots | Delayed `20f7a52e0c8049379c1612a1471f0f47`: 10.070s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0060, P03=0.0387, P04=0.0003, P06=0.4794, P07=0.0304, P08=3.0000, P08_processing_duration=0.0004, P09=10.0697, P12=189.2149, P12_agent_process=110.3066, P12_ppocr_worker_process=189.2149 | 1 |
| cavebots | Delayed `10e2d22c0f5e4aa08b993ded9760256b`: 10.038s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0063, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.4796, P07=0.0012, P08=2.0000, P08_processing_duration=0.0008, P09=10.0378, P10=7.5704, P11=7.6055, P12=154.9624, P12_agent_process=108.9225, P12_ppocr_worker_process=154.9624 | 1 |
| cavebots | Delayed `e834b8f849f04010ac3df1905e566b32`: 10.036s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0069, P03=0.0344, P04=0.0011, P05=0.0000, P06=0.5156, P07=0.0006, P08=2.0000, P08_processing_duration=0.0014, P09=10.0357, P10=7.0535, P11=7.0880, P12=177.9765, P12_agent_process=102.8843, P12_ppocr_worker_process=177.9765 | 1 |
| cavebots | Delayed `4d68e253eb9a4da1bbc91e3b62916083`: 10.035s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0039, P03=0.0338, P04=0.0015, P05=0.0000, P06=0.1106, P07=0.0006, P08=1.0000, P08_processing_duration=0.0008, P09=10.0350, P10=7.8856, P11=7.9194, P12=172.7734, P12_agent_process=102.8910, P12_ppocr_worker_process=172.7734 | 1 |
| cavebots | Delayed `c6e0dee2fdf644fbb1395767b6f32ec8`: 10.034s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0043, P03=0.0328, P04=0.0003, P05=0.0000, P06=0.2938, P07=0.0005, P08=3.0000, P08_processing_duration=0.0011, P09=10.0339, P10=7.8064, P11=7.8392, P12=164.9664, P12_agent_process=183.4865, P12_ppocr_worker_process=164.9664 | 1 |
| cavebots | Delayed `9f157f0f165f49dd98c9c415cd2fb568`: 10.033s vs 10.000s | N/A | N/A | P01=0.0253, P02=0.0053, P03=0.0312, P04=0.0010, P05=0.0000, P06=0.1067, P07=0.0012, P08=2.0000, P08_processing_duration=0.0009, P09=10.0329, P10=7.7812, P11=7.8124, P12=171.8615, P12_agent_process=104.2880, P12_ppocr_worker_process=171.8615 | 1 |
| cavebots | Delayed `fe9a16c95004490cb5c3a700b4d41efa`: 10.032s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0042, P03=0.0307, P04=0.0003, P05=0.0000, P06=0.5025, P07=0.0005, P08=3.0000, P08_processing_duration=0.0012, P09=10.0318, P10=7.7323, P11=7.7630, P12=175.4761, P12_agent_process=103.9608, P12_ppocr_worker_process=175.4761 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0009 | 0.0009 | 17 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0019 | 0.0019 | 17 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0022 | 0.0022 | 17 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0001 | 0.0002 | 371 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 12 |
| off_line | Gameplay callback duration (P06) | 0.0939 | 0.1837 | 0.3252 | 371 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.1309 | 0.1309 | 17 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 371 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0006 | 0.0032 | 371 |
| off_line | Strategic request interval (P09) | 6.1064 | 9.9997 | 9.9997 | 16 |
| off_line | Strategic inference duration (P10) | 2.0463 | 4.6569 | 4.6569 | 16 |
| off_line | Total strategic request duration (P11) | 2.0473 | 4.6591 | 4.6591 | 16 |
| off_line | Agent/OCR worker CPU utilization (P12) | 126.8864 | 219.1152 | 342.7993 | 724 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.2033 | 134.6523 | 187.1884 | 371 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 171.7580 | 232.9201 | 342.7993 | 353 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2346 | 0 | 2346 | 0 |
| blarglike | 2333 | 0 | 2333 | 0 |
| cavebots | 1683 | 0 | 1683 | 0 |
| off_line | 1839 | 0 | 1839 | 0 |
