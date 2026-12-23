# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score stayed at 0 throughout the 100-second episode. Screenshots show the Play menu at sampled times, so gameplay apparently never began; no kills or survival outcome can be established. Three confirmed fire-only actions occurred near the start, but their effect is unmeasured.
Evidence: score_progression, benchmark_score, representative_screenshots, executions, gameplay_outcome_metrics

#### Recovery

A start opportunity was marked started at 1.2 s but unconfirmed; start_count and restart_count are both 0. No restart effectiveness can be demonstrated. The Play menu remained visible in sampled screenshots, suggesting the start click did not activate play, though its cause is uncertain.
Evidence: start_restart_metrics, representative_screenshots

#### Execution

Three short left-button fire actions at normalized position (0.2, 0.5) were physically confirmed and completed with no execution errors. They supplied no movement input, and no outcome was assessed; therefore they cannot be called effective or ineffective. There was then a 98.6-second interval requiring visual-state review, with no recorded input activity.
Evidence: script_execution, executions, input_activity, gameplay_outcome_metrics

#### Strategic LLM

No strategic requests or responses occurred, so recommendation quality and contribution are unknown; no strategy can be credited for the score.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR regions, recognized failure messages, or failure-message assessments were recorded. The persistent menu is visible, but no explicit failure message is evidenced.
Evidence: gameplay_failure_metrics, current_state_metrics, representative_screenshots

#### Memory

No strategic memory entries were recorded; usefulness or retention cannot be assessed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Make start activation verifiable: click the visible Play control, then check for a gameplay-state transition and retry or diagnose if the menu remains. This addresses the strongest evidenced blocker to any score. (evidence: start_restart_metrics, representative_screenshots, benchmark_score)
2. After confirmed start, use movement plus continuous fire aimed at opposing ships; current actions only held fire at one fixed position and did not move. Measure score/health before and after before judging the pattern. (evidence: game_context, executions, objective_indicator_metrics, gameplay_outcome_metrics)
3. Add periodic state checks and record score, health, and failure-message OCR during the run so prolonged inactivity can be distinguished from a game state that needs no input. (evidence: input_activity, current_state_metrics, gameplay_failure_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score was 0 overall: the run remained on Floor 1 with Score 1/High Score 1 in reviewed gameplay frames and never reached the stairs. Battery was spent on extensive movement and eventually depleted; repeated movement after the score stopped changing is consistent with wasted actions, though exact tile-level effectiveness is not established by the supplied telemetry. Movement execution itself was reliable: 103/103 verified steps completed, but there is no outcome-assessment or pixel-change coverage for those executions.
Evidence: gga-1:blarglike:124, gga-1:blarglike:232, gga-1:blarglike:336, gga-1:blarglike:464, gga-1:blarglike:940, gga-1:blarglike:1916

#### Recovery

The initial start was confirmed but took about 40.1 s, an ineffective delay for a battery-limited game. A restart opportunity was marked started around 49.8 s, but restart_count remained 0 and it was not confirmed; subsequent inputs do not establish that a fresh run began. At 95.8 s the view still showed Battery 50/50 and Floor 1, but score remained zero, so any restart benefit is uncertain.
Evidence: gga-1:blarglike:4, gga-1:blarglike:124, gga-1:blarglike:1916

#### Execution

No script-validation or execution failures occurred; all 103 verified steps completed with confirmed physical inputs. However, actions often bundled two arrow keys, which is not shown to reliably implement grid routing; repeated identical directions and idle periods also consumed substantial elapsed time. In particular, repeated rightward actions occurred in multiple stretches, and late gameplay had a 49.6 s no-input interval. These are concerning patterns, not proof of individual ineffective moves: action-level visual/outcome assessment is absent.
Evidence: fd9746a309654370982d2f83483357e0, 607f8b3788cc4b07adf072e364ed8a40, e983e10786ee40b9abac15b0f843674d, gga-1:blarglike:1916

#### Strategic LLM

No strategic requests or responses were recorded, so there is no evidence of strategic recommendations, their quality, or contribution to play.

#### OCR

No OCR text regions, recognized failure messages, or failure-message assessments were recorded. The supplied instructions state that zero battery ends a run and displays a mission-success/restart prompt, but telemetry does not confirm that this message was detected during the episode.

#### Memory

No strategic memory was recorded; useful or retained gameplay memory therefore cannot be assessed. The supplied game instructions do provide actionable constraints—each move, including wall bumps, costs battery; arrows move one grid step per press and presses during animation are ignored—but the trace does not show these being applied to a route plan.

#### Prioritized recommendations

1. Replace open-ended directional repetition with visual, one-step routing: identify player, flowers/batteries, and stairs; choose a traversable route that collects worthwhile nutrients while preserving battery to reach the stairs. Reassess after each move or short sequence rather than continuing without visible progress. (evidence: gga-1:blarglike:124, gga-1:blarglike:232, gga-1:blarglike:336, gga-1:blarglike:940, gga-1:blarglike:1916)
2. Avoid simultaneous direction inputs and avoid wall-bumping or idle waits as movement substitutes; issue a single arrow per grid step and confirm the resulting position before continuing. This directly targets the game's one-step controls and battery cost, although the screenshots alone cannot prove which previous inputs bumped walls. (evidence: gga-1:blarglike:124, gga-1:blarglike:232, gga-1:blarglike:336)
3. Make start/restart recovery prompt-driven and fast: confirm the start screen, press the instructed key, then verify active gameplay immediately; on battery depletion, press R and verify a fresh battery/score state before routing. Do not count a restart attempt as successful without confirmation. (evidence: gga-1:blarglike:4, gga-1:blarglike:124, gga-1:blarglike:1916)

### cavebots

**Status:** complete

#### Gameplay

Poor progress: best battle reached 89 s (0.1483 normalized) before the score reset after a new battle began; no 600 s win. Many repeated clicks and key holds produced no attributable score/health/resource deltas in the execution records. Screenshots show the Core/tunnel, repeated unreachable-block feedback, and later camera views away from the Core; exact action effects are mostly unverified.
Evidence: gga-1:cavebots:4, gga-1:cavebots:744, gga-1:cavebots:1020, gga-1:cavebots:1736, gga-1:cavebots:1976, gga-1:cavebots:1988, health-step-296, health-step-301, stop-final

#### Recovery

One restart was initiated at 94.8 s and a PLAY click physically completed, but restart metrics report zero confirmed starts and one unconfirmed opportunity. The score subsequently restarted at 1 s, consistent with a new battle, though the evidence does not confirm that this click caused it. Restart effectiveness is therefore uncertain; no earlier restart opportunity is recorded.
Evidence: restart-click-play-d3794cd8b6dc, gga-1:cavebots:1924, gga-1:cavebots:1944, health-step-321, health-step-326

#### Execution

Input delivery was generally reliable: 98 of 98 completed verified steps, with one pending/unconfirmed step and no script validation or execution failures. Repeated left-click batches (20, 5, 9, 20, 12) and repeated movement/key batches are observable, but their gameplay outcomes are unassessed; the screenshot explicitly shows “can't dig here” / “Unreachable block.” Some clicks and keypresses coincided with positive Energy/Stone changes, but attribution is uncertain and none of the sampled executions report score, health, or resource deltas.
Evidence: gga-1:cavebots:744, gga-1:cavebots:1020, gga-1:cavebots:1736, gga-1:cavebots:1976, gga-1:cavebots:1988

#### Strategic LLM

No strategic requests, responses, recommendations, or measured strategic contribution were recorded. Recommendation quality cannot be assessed; none is evidenced as helping or harming the run.

#### OCR

No OCR-recognized failure messages or classified messages were recorded. Visual context nevertheless shows an explicit unreachable-block / cannot-dig message, so the zero OCR count is a coverage gap, not evidence that no instruction or failure feedback appeared.
Evidence: gga-1:cavebots:744, gga-1:cavebots:1988

#### Memory

No strategic memory entries were recorded; useful or retained memory cannot be demonstrated.

#### Prioritized recommendations

1. Use the visible contextual hints and validate target reachability before each dig; after “Unreachable block” or “can't dig here,” change to an adjacent reachable block rather than repeating the same click pattern. This is the clearest evidenced avoidable failure pattern. (evidence: gga-1:cavebots:744, gga-1:cavebots:1988)
2. Establish a deliberate early build/economy/defense sequence, confirming each placement and resource change before proceeding; the run shows Energy rising while Iron and Stone remain 0 in sampled views, and no confirmed generator, turret, or factory progression. (evidence: gga-1:cavebots:4, gga-1:cavebots:1020, gga-1:cavebots:1736)
3. Track battle lifecycle and verify defeat/PLAY transitions. Start the next battle promptly after defeat, but confirm the clock and battle state; the final restart was unconfirmed and the 89 s best was not improved in the remaining trace. (evidence: health-step-296, health-step-301, restart-click-play-d3794cd8b6dc, health-step-321, stop-final)
4. Add correlated outcome checks for score, health, resources, and OCR after action batches so effective versus ineffective inputs can be distinguished; the current execution outcome assessment is 0/99 despite 73.7% screenshot coverage. (evidence: stop-final)

### off_line

**Status:** complete

#### Gameplay

Score reached 38 (normalized 0.0487) by 45.4 s, then remained flat through 100 s. Long early plateaus and the final 54.6 s with no score gain indicate poor sustained on-line play; the later screenshots show the title screen, consistent with the run being inactive/ended, but do not establish why. [health-step-226, stop-final, gga-1:off_line:1004, gga-1:off_line:1996]
Evidence: health-step-226, stop-final, gga-1:off_line:1004, gga-1:off_line:1996

#### Recovery

One start was confirmed but took 17.08 s; one restart was confirmed in 0.44 s. A further restart opportunity was only started and unconfirmed. These counts show slow initial start and fast confirmed restart, but do not explain the long start latency or whether the final attempt could have recovered. [03e0dd69a7e24bb9acb5f6b1ef7b8069, 042874981d7342a09f638c68d6a70cf4, 9e032c87a74e4c0c9240411a287ac236]
Evidence: 03e0dd69a7e24bb9acb5f6b1ef7b8069, 042874981d7342a09f638c68d6a70cf4, 9e032c87a74e4c0c9240411a287ac236

#### Execution

248 steps completed; no validation or execution failures, with one final unverified/pending step. Confirmed controls include repeated single-direction and diagonal arrow holds plus idle intervals. Score rose during early play and again around 39–45 s, but execution-level score/health deltas are absent, so no specific key pattern can be credited as effective or labeled ineffective. Repeated patterns and idle intervals warrant review, not causal attribution. [0050b4188cb940f88dd449019f26ac5c, 7ae60b6335444f54a9695ab4caee1fa4, health-step-36, health-step-226]
Evidence: 0050b4188cb940f88dd449019f26ac5c, 7ae60b6335444f54a9695ab4caee1fa4, health-step-36, health-step-226

#### Strategic LLM

No strategic requests, responses, or findings were recorded, so recommendation quality and contribution are unknown/not assessable. [strategic_requests]
Evidence: strategic_requests

#### OCR

No OCR-recognized or detected failure messages and no current-state records were supplied. The title-screen images display the game instructions, including Space to start, arrow-key movement, staying on the green line, collecting blue squares, and avoiding orange squares; these are instructions, not observed failure messages. [gga-1:off_line:4, gga-1:off_line:1004]
Evidence: gga-1:off_line:4, gga-1:off_line:1004

#### Memory

No strategic memory entries were recorded. Whether any other retained memory existed or influenced play is unknown. [strategic_memory]
Evidence: strategic_memory

#### Prioritized recommendations

1. Make play state-aware: verify start/restart success promptly, then continually observe the playfield and steer toward the green line while avoiding orange hazards; use blue healing squares when feasible. The score stopped increasing after 45.4 s, and later sampled frames show the title screen, but the exact failure cause is unknown. (evidence: health-step-226, stop-final, gga-1:off_line:1004, gga-1:off_line:1996)
2. Reduce initial start latency by recognizing the title screen and pressing Space directly, then confirming the transition before issuing extended steering. The confirmed start took 17.08 s; the confirmed restart took 0.44 s. (evidence: 03e0dd69a7e24bb9acb5f6b1ef7b8069, 042874981d7342a09f638c68d6a70cf4)
3. Add before/after visual and score/health checks to steering chunks, especially repeated holds and idle spans; adjust from observed state rather than repeating a fixed pattern. Existing execution records lack outcome deltas and the repeated-action candidates explicitly require visual review. (evidence: 3e80463c224?, measurement_coverage, health-step-226)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is effectively absent across all four games: deterministic score/resource records are empty, and pixel-change, score-change, health-change, and resource-change coverage are 0%. Physical input completion is therefore not evidence of gameplay effect. [measurement_coverage]
- State/lifecycle handling is weak: starts and restarts are sometimes left unconfirmed, and long score-flat/inactive stretches were not reliably detected or acted on. [start_restart_metrics, score_progression, input_activity]
- OCR and strategic evidence are absent in every game, including a visible Cavebots unreachable-block message; the harness cannot reliably turn feedback into a correction. [gameplay_failure_metrics, strategic_requests, gga-1:cavebots:744, gga-1:cavebots:1988]
- Screenshot sampling is incomplete for assessment (8 reviewed frames per game); Cavebots also has only 73.7% before/after screenshot coverage and other games have no pixel-change coverage. [representative_screenshots, measurement_coverage]

### Game-specific problems

- Asteroid Capitalist: score stayed at 0; reviewed frames remained on the Play menu despite three completed fire-only inputs. Start was unconfirmed, so gameplay never being entered is the leading interpretation, not a proven cause. [benchmark_score, representative_screenshots, start_restart_metrics]
- Blarglike: remained on Floor 1 with no final score; movement depleted battery without reaching stairs. Start took about 40.1 s, restart was unconfirmed, and repeated/bundled directions lack verified tile outcomes. [benchmark_score, gga-1:blarglike:124, gga-1:blarglike:1916, start_restart_metrics]
- Cavebots: best battle score reached 89 s (0.1483 normalized) then plateaued; later score reset but the apparent new battle was not confirmed. Screens show unreachable/cannot-dig feedback and sampled resources do not show confirmed build progression. [benchmark_score, gga-1:cavebots:744, gga-1:cavebots:1020, gga-1:cavebots:1988]
- Off Line: score reached 38 (0.0487 normalized) by 45.4 s and stayed flat through the end; later frames show title screen, but do not establish why play stopped. Initial start took 17.08 s; a confirmed restart was fast (0.44 s). [benchmark_score, gga-1:off_line:1004, gga-1:off_line:1996, start_restart_metrics]

### Transferable gameplay knowledge

- Separate execution success from gameplay success: use confirmed inputs as delivery evidence only; require observed state/score/resource deltas before crediting an action pattern. [script_execution_counts, measurement_coverage]
- Make start/restart transitions explicit and verified before continuing; a lifecycle opportunity marked started is not a confirmed recovery. [start_restart_metrics]
- Use feedback-driven, short action batches with state checks; stop or change strategy when score or visible progress plateaus. [score_progression, gga-1:cavebots:744, gga-1:off_line:1004]
- Game rules that can transfer as control principles: respect discrete per-press grid movement and resource cost in Blarglike; validate target reachability in Cavebots; follow the green line, avoid orange hazards, and seek blue squares in Off Line. [gga-1:blarglike:124, gga-1:cavebots:1988, gga-1:off_line:4]

### Script consolidation decisions

- Consolidate generic start/restart handling into a shared state machine: identify prompt, issue the appropriate action, verify transition, and retry/diagnose rather than counting unconfirmed attempts. Keep game-specific controls and prompt recognition separate. [start_restart_metrics, gga-1:asteroid_capitalist:4, gga-1:off_line:4]
- Consolidate repeated CPU key/click variants into parameterized primitives (single key, key chord, click coordinate, idle) with game-specific policies. Preserve explicit single-step controls for Blarglike; do not assume diagonal/chord equivalence. [script_execution_counts, gga-1:blarglike:124]
- Do not merge game strategies into one fixed action loop: Blarglike needs route/battery planning, Cavebots needs reachable-target/build decisions, and Off Line needs visual steering. [game_context, gga-1:cavebots:1988, gga-1:off_line:4]

### Prioritized recommendations

- P0 — Repair shared instrumentation and feedback loop: correlate each action batch with before/after score, health, resources, screenshots, and OCR; expose pending/unconfirmed lifecycle and execution states. This is prerequisite to distinguishing ineffective play from unobserved outcomes. [measurement_coverage, start_restart_metrics, gameplay_failure_metrics]
- P1 — Fix activation and recovery verification first, especially Asteroid Capitalist (0 score with menu visible) and Blarglike (slow start, unconfirmed restart); then promptly confirm Off Line/Cavebots transitions. [benchmark_score, representative_screenshots, start_restart_metrics]
- P2 — Replace unguided repetition with game-specific closed-loop play: Blarglike route one grid step at a time toward worthwhile pickups and stairs while budgeting battery; Cavebots stop repeating unreachable digs and verify reachable placement/resource progression; Off Line steer from current hazards/line and verify progress. [gga-1:blarglike:124, gga-1:blarglike:1916, gga-1:cavebots:744, gga-1:cavebots:1988, gga-1:off_line:1004]
- P3 — Asteroid Capitalist, after confirmed start, test movement plus continuous fire against visible opponents rather than fixed-position fire alone; evaluate with score/health deltas before retaining the pattern. [executions, game_context, benchmark_score]
- P4 — Gate all long action sequences on progress: use short batches and a plateau/recovery trigger. Cavebots plateaued at 89 s; Off Line gained no score after 45.4 s. [health-step-296, health-step-301, health-step-226]

## Deterministic evidence and metrics

## asteroid_capitalist — v332-20261222_221437-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v332-20261222_221437-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 18 change(s) across Battery: 6 increased and 12 decreased; maximum values changed in 0 reading(s); 18 change(s) overlap verified script executions. Progress attribution: 0 passive, 16 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## cavebots — v332-20261222_221437-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy, Stone: 10 increased and 0 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 3 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## off_line — v332-20261222_221437-gcastarter_r01_04_off_line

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
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 40.07s | N/A | 40.07s | 1 | 1 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | 17.08s | 0.44s | 8.76s | 2 | 1 |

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
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
