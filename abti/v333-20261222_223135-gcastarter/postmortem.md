# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score stayed at 0 throughout the 100-second episode. The sampled frames show the title/menu screen at both early and late times, so the run did not visibly progress into gameplay. Three short firing actions were physically confirmed, but none included movement; their gameplay effect cannot be established from the available measurements.
Evidence: health-step-1, health-step-6, health-step-11, health-step-391, stop-final, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:1928, 0e3062bb76a247af970e31b6f89ca348, cd18f1004e454ec9a237e8860092164e, 6d122532c98f4ec9a237e8860092164e

#### Recovery

One start opportunity was recorded as started, but it was unconfirmed; start_count and restart_count were both 0. The title screen remained visible in sampled frames through the end, indicating no observed successful start or restart. The cause of the failure is uncertain; the trace does not establish that the clicks missed the Play button.
Evidence: 403537bf47e14c3ea2b63dfdfb51e0d2, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:1928

#### Execution

Three firing-only scripts completed with confirmed physical inputs: left mouse held at normalized (0.2, 0.5), converted to pixel position (320, 500), for 200 ms each. Execution succeeded mechanically, but there is no measured score, health, resource, or pixel-change outcome; none can be labeled effective or ineffective with confidence. No movement or restart action is recorded.
Evidence: 0e3062bb76a247af970e31b6f89ca348, cd18d432af094eca9bfcf0da2ab58f35, 6d122532c98f4ec9a237e8860092164e

#### Strategic LLM

No strategic requests or responses were recorded, so recommendation quality or contribution cannot be assessed. The stated objective and controls call for surviving while destroying rival ships; no gameplay strategy was observed.
Evidence: strategic_requests, strategic_memory, strategic_llm

#### OCR

No OCR regions, recognized failure messages, or failure-message classifications were recorded. No significant failure instruction or message is available to report.
Evidence: gameplay_failure_metrics, current_state_metrics

#### Memory

No strategic memory entries were supplied; useful or retained memory cannot be assessed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Prioritize reliably clicking Play and verifying a transition to active gameplay before attempting combat; if the screen remains on the menu, retry with a fresh observation and a click centered on the visible button. (evidence: 403537bf47e14c3ea2b63dfdfb51e0d2, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:1928)
2. After confirming gameplay, combine movement (WASD/arrows) with mouse aiming and sustained fire, then check score and survival indicators before repeating or adjusting the pattern. This is a control-informed hypothesis, not a demonstrated effective tactic in this run. (evidence: game_context, 0e3062bb76a247af970e31b6f89ca348, health-step-1, stop-final)
3. Add outcome checks after actions—especially score, health, and before/after gameplay screenshots—so repeated firing can be classified as effective, ineffective, or uncertain rather than merely physically executed. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, 0e3062bb76a247af970e31b6f89ca348, cd18d432c98f4ec9a237e8860092164e, 6d122532c98f4ec9a237e8860092164e)

### blarglike

**Status:** complete

#### Gameplay

Very poor progress: score rose from 0 to 3 by about 72 s, then remained there; the final raw score is 0 while the final normalized score is 0.00222. The objective is to gather nutrients and descend before battery depletion. Screenshots show Floor 1 throughout sampled frames, and battery readings fluctuate substantially (e.g. 34/50, 8/50, 50/50, 10/50), but causality cannot be assigned from pixels alone. Many moves used simultaneous opposing/perpendicular directions, which is not supported by the one-step-per-arrow controls and likely wastes battery; exact move outcomes are unmeasured.
Evidence: gga-1:blarglike:192, gga-1:blarglike:368, gga-1:blarglike:680, gga-1:blarglike:1068, gga-1:blarglike:1568, gga-1:blarglike:1948

#### Recovery

Start was confirmed but slow (43.94 s); one restart was confirmed after 10.23 s, and another restart opportunity was started but unconfirmed. The trace includes restart-labeled arrow presses as well as R presses; completion of a physical input is not evidence that the game restarted. Recovery effectiveness is therefore mixed/uncertain.
Evidence: gga-1:blarglike:4, gga-1:blarglike:680

#### Execution

All 175 counted script steps completed, with no validation or execution failures; however, execution reliability did not translate into verified game progress. Inputs frequently combined two arrow keys, and long repeated-direction chunks were issued; deterministic outcome metrics assess 0/175 executions because pixel/score/resource deltas are absent. Do not label individual action patterns effective or ineffective from these counts alone. Idle chunks also consumed repeated time without input, and their game-state effect is unknown.
Evidence: gga-1:blarglike:192, gga-1:blarglike:368

#### Strategic LLM

No strategic requests or responses occurred, so there is no strategic recommendation quality or contribution to assess. Absence of a strategic path is a likely capability gap, not proof it caused the low score.

#### OCR

No OCR-recognized failure messages or failure-state measurements were recorded. The game instructions state that battery reaching 0 ends the run and displays a mission-success/restart prompt; the trace does not establish that this message was seen. The sampled final score plateau and Floor 1 visuals do not establish the exact terminal cause.
Evidence: gga-1:blarglike:1568, gga-1:blarglike:1948

#### Memory

No strategic memory entries were recorded; consequently, no retained useful memory can be established. The supplied game context itself is useful guidance: single-arrow grid steps, every move including wall bumps costs battery, and the goal is descend after gathering nutrients.

#### Prioritized recommendations

1. Replace multi-key/random repeated chunks with a visually grounded, single-arrow-at-a-time route: identify nearby flowers, batteries, walls, and stairs; verify each step before committing another. This targets the clear score shortfall while respecting costly moves. (evidence: gga-1:blarglike:192, gga-1:blarglike:368, gga-1:blarglike:680)
2. Track battery and nutrients after actions, avoid wall bumps and idle waiting, and descend promptly when the battery budget requires it; explicitly check for the terminal prompt and use R only when restart is confirmed necessary. (evidence: gga-1:blarglike:1568, gga-1:blarglike:1948)
3. Improve evidence collection/assessment: capture readable state and before/after outcomes for actions, especially around repeated inputs and restart attempts, so effective routes and failures can be distinguished rather than inferred. (evidence: gga-1:blarglike:192, gga-1:blarglike:680)

### cavebots

**Status:** complete

#### Gameplay

Score reached 89 seconds, then the battle ended; after restart the short run had reached 2 seconds by trace end. Much of the observed play appears to repeat clicks on blocks that the UI labels “Unreachable block” or “Error: can't dig here,” while Iron and Stone remain 0 in the sampled views. This suggests the intended dig/build progression was not achieved, though the screenshots alone do not establish which action caused the later defeat.
Evidence: health-step-291, health-step-296, stop-final, gga-1:cavebots:440, gga-1:cavebots:728, gga-1:cavebots:1724, gga-1:cavebots:1992

#### Recovery

One restart was confirmed, with a 4.57-second restart opportunity; the trace does not record an initial start opportunity. The restart was followed by score increasing from 0 to 2 before the trace ended. There is not enough evidence to judge whether restarting was strategically timely or whether the second battle survived longer.
Evidence: 142410b105a745638b266ba1bd43a1bf, health-step-316, stop-final

#### Execution

Execution was mostly reliable: 100 steps completed and confirmed, with no validation or execution failures; one final click remained unverified. Repeated left-click batches and repeated arrow/W camera-navigation inputs are evident, but there are no measured score, health, or resource outcomes tied to individual executions. The repeated clicks are therefore plausible ineffective patterns, not proven ineffective actions. The screenshot explicitly shows unreachable/invalid digging feedback.
Evidence: step_status_counts, ff0de273133c42e29477e1d04775958b, gga-1:cavebots:440, gga-1:cavebots:728, gga-1:cavebots:1724, input_activity

#### Strategic LLM

No strategic LLM requests, responses, or recommendations were recorded, so strategic recommendation quality and contribution cannot be assessed.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

Automated OCR/failure-message metrics are empty, but supplied screenshots visibly contain “Unreachable block” and “Error: can't dig here.” These are useful visual instructions/failure feedback; the evidence does not show that the agent recognized or adapted to them.
Evidence: gameplay_failure_metrics, gga-1:cavebots:440, gga-1:cavebots:728, gga-1:cavebots:1724

#### Memory

No strategic memory entries were recorded; no retained or useful memory can be demonstrated from this run.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. Stop repeating clicks on inaccessible or non-diggable blocks. Use the visible feedback to select an adjacent reachable block next to open ground, then verify the resulting change before repeating. (evidence: gga-1:cavebots:440, gga-1:cavebots:728, gga-1:cavebots:1724, input_activity)
2. Prioritize opening the Core’s tunnel and collecting Iron/Stone, then build generators, turrets, and bot factories as resources allow; the sampled screens show both materials at 0 and do not show a developed defensive setup. (evidence: gga-1:cavebots:4, gga-1:cavebots:440, gga-1:cavebots:728, gga-1:cavebots:1004, gga-1:cavebots:1992)
3. After any meaningful action batch, inspect the game state and confirm progress rather than spending long intervals on repeated clicks or camera movement. Track the battle timer across defeat/restart to distinguish surviving longer from merely resetting the score clock. (evidence: input_activity, health-step-291, health-step-316, 142410b105a745638b266ba1bd43a1bf)
4. Add OCR/state instrumentation for visible failure prompts and resource/health changes so future runs can classify action effectiveness and adapt to invalid-target messages. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, current_state_metrics)

### off_line

**Status:** complete

#### Gameplay

Off Line requires staying on the green line to score, collecting blue healing squares, and avoiding orange hazards. The run reached raw score 38 (normalized 0.0487), then stopped scoring by 45.4 s and remained at 38 through 100 s; screenshots at 50.2–99.8 s show the title/start screen, consistent with no sustained play after that point. The score drops at 17.4, 23.4, and 35.4 s coincide with apparent run resets in the progression, but causality is not established. Gameplay outcomes for individual actions are unassessed; action patterns cannot be labeled effective or ineffective from this trace alone.
Evidence: gga-1:off_line:4, gga-1:off_line:748, gga-1:off_line:1004, gga-1:off_line:1244, gga-1:off_line:1992, stop-final, health-step-86, health-step-116, health-step-176

#### Recovery

One start was confirmed but took 17.08 s on average; one restart was confirmed in 0.43 s. A second restart opportunity was marked started but unconfirmed, so restart completion was not consistently verified. Later screenshots show the game at its title screen with score 38, suggesting the run was not active near the end; the trace does not establish why.
Evidence: gga-1:off_line:4, gga-1:off_line:1004, gga-1:off_line:1992

#### Execution

Of 249 eligible executions, 248 were physically confirmed and completed; one was unverified/pending. No script validation or execution failures were recorded. Repeated short action chunks (including directional combinations and idle) occurred, but there are no correlated score, health, resource, or pixel-change measurements to prove which patterns helped or hurt. Long no-input intervals also occurred and are flagged for visual review; do not infer their cause from the flat score alone.
Evidence: bce24760f7314e5b8db046ba441c6fae, 0af054ed350d4584818ab8058a8ce53a, a2243b6b91494f5199b58bd3e08d915c, gameplay_outcome_metrics, input_activity

#### Strategic LLM

No strategic LLM requests or responses were recorded, so there is no evidence to assess recommendation quality or strategic contribution. This is not evidence that strategic advice would have been ineffective.
Evidence: strategic_llm, strategic_requests

#### OCR

No OCR text regions, recognized failure messages, or strategically classified messages were recorded. The visible title screen instructs the player to press Space to start, stay on the green line, collect blue squares, and avoid orange squares; no failure message is visible in the supplied screenshots.
Evidence: gga-1:off_line:4, gga-1:off_line:1004, gameplay_failure_metrics

#### Memory

No strategic memory entries were recorded. The run supplies useful task instructions through the game's title screen, but there is no evidence that these instructions were retained or reused as memory.
Evidence: strategic_memory, gga-1:off_line:4

#### Prioritized recommendations

1. Make gameplay state-aware: detect the title/death screen, press Space promptly, then verify the game has entered active play before steering. Avoid leaving the run idle at the title screen; this is the clearest score opportunity given the long score plateau and late title-screen frames. (evidence: gga-1:off_line:1004, gga-1:off_line:1244, gga-1:off_line:1992, start_restart_metrics)
2. Use short, visually checked steering corrections to remain on the green line; prioritize line time over speculative movement, collect blue healing squares only when reachable without leaving the line, and avoid orange squares. Current data does not identify a winning directional pattern, so validate candidate actions against before/after screenshots and score/health observations. (evidence: gga-1:off_line:4, gameplay_outcome_metrics, input_activity)
3. Reduce start latency and verify recovery transitions. The confirmed start averaged 17.08 s versus 0.43 s for the confirmed restart, and one restart was unconfirmed; trigger Space based on observed state and confirm the resulting screen promptly. (evidence: start_restart_metrics, gga-1:off_line:4, gga-1:off_line:1004)
4. Add correlated outcome instrumentation for action chunks (score, health, resource, and screenshot deltas) before classifying actions as effective or ineffective; only one of 249 eligible executions lacks physical confirmation, but none have outcome attribution. (evidence: gameplay_outcome_metrics, script_execution, input_activity)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is effectively absent across all games: deterministic metrics report zero score/resource/health records and zero pixel-change coverage, so physically confirmed actions cannot be evaluated or linked to results.
- OCR/failure-message metrics are empty even where screenshots visibly contain actionable Cavebots errors; sparse screenshot selection and missing action-linked state make adaptation and causal diagnosis difficult.
- Lifecycle handling is inconsistent: confirmed starts are slow in Blarglike and Off Line, and multiple start/restart opportunities remain unconfirmed. Physical input completion is not being treated as verified game-state transition.

### Game-specific problems

- Asteroid Capitalist: score stayed at 0 and sampled screens remained at the title/menu; only three firing-only actions were confirmed, with no observed start or gameplay. Prioritize transition into play, not combat tuning.
- Blarglike: score peaked at 3 around 72 s and finished at 0 raw (normalized 0.00222); sampled views stayed on Floor 1. Multi-arrow combinations and repeated chunks do not respect the supplied single-step control model; exact action effects remain unmeasured.
- Cavebots: score advanced to 89 before battle end, then only 2 after restart. Screens show repeated inaccessible/non-diggable targets and Iron/Stone at 0; the intended resource/build progression was not observed. One final click is pending/unverified.
- Off Line: score reached 38 (normalized 0.0487) by 45.4 s and then plateaued; late screenshots show the title screen. Starts/restarts were not consistently verified. Score drops align with apparent resets, but cause is unproven.

### Transferable gameplay knowledge

- Treat gameplay as a verified state machine: observe menu/game/death state, issue the relevant start/restart input, then confirm the transition before issuing gameplay actions.
- Use each game's stated objective and control model rather than generic repeated inputs: single-arrow grid navigation in Blarglike; accessible digging/resource collection and construction in Cavebots; green-line survival in Off Line; movement plus aiming/fire only after Asteroid Capitalist is active.
- Use short action batches followed by fresh observation. Stop or change a pattern when state does not advance; do not infer that a completed physical input had a gameplay effect.
- Current benchmark evidence supports input-delivery reliability, not transferable action efficacy: most steps completed, but outcome measurements are absent.

### Script consolidation decisions

- Consolidate start/restart scripts into state-gated lifecycle routines that select controls from the observed screen and require transition confirmation; do not treat arrow-labeled restart scripts as successful recovery without evidence.
- Replace Blarglike's many multi-arrow/repeated scripts with a small parameterized single-direction step routine that observes after each move; retain route choices as game-specific policy, not separate hard-coded scripts.
- For Cavebots, consolidate coordinate-specific clicks into an observation-grounded target-selection/dig routine with explicit invalid-target feedback handling; do not preserve repeated inaccessible-target clicks as reusable macros.
- Keep Off Line steering and Asteroid Capitalist combat routines game-specific; share only the generic observe-act-confirm and outcome logging harness.

### Prioritized recommendations

- P0 — Add action-correlated outcome capture across games: score, health/resources, screenshot/pixel deltas, and OCR-visible prompts before/after each meaningful batch. Without this, score optimization and failure attribution are guesswork.
- P1 — Fix lifecycle verification first: promptly start/restart based on observed screen and confirm active play. This is the most direct opportunity for Asteroid Capitalist's zero score and Off Line's late title-screen plateau, and addresses slow/unconfirmed transitions in Blarglike.
- P1 — Cavebots: stop invalid-target repetition; select reachable blocks, verify digging, collect Iron/Stone, then build defenses/producers as resources allow. This targets visible failure feedback and absent resource progression.
- P2 — Blarglike: route one grid step at a time toward nutrients, batteries, and stairs while budgeting battery and avoiding walls/idle time; verify each step rather than issuing multi-key chunks.
- P2 — Off Line: maintain active play with short visually checked corrections to stay on the green line; avoid hazards and collect healing only when safely reachable. Candidate steering patterns must be tested, not assumed.
- P3 — Asteroid Capitalist: once active gameplay is confirmed, test movement plus mouse aim/fire and retain only patterns that produce measurable score/survival improvement.

## Deterministic evidence and metrics

## asteroid_capitalist — v333-20261222_223135-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v333-20261222_223135-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 51 change(s) across Battery: 16 increased and 35 decreased; maximum values changed in 0 reading(s); 51 change(s) overlap verified script executions. Progress attribution: 0 passive, 45 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## cavebots — v333-20261222_223135-gcastarter_r01_03_cavebots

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

- Average findings length: unavailable across 0 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v333-20261222_223135-gcastarter_r01_04_off_line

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
| blarglike | 43.94s | 10.23s | 27.09s | 2 | 1 |
| cavebots | N/A | 4.57s | 4.57s | 1 | 0 |
| off_line | 17.08s | 0.43s | 8.76s | 2 | 1 |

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
