# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score stayed at $0 throughout the 100-second episode. The agent did not reach gameplay: all supplied screenshots show the title/menu screen, including at 96.2 s. Three brief fire-only executions occurred, with no movement and no measured score, health, or resource change. Their gameplay effectiveness is therefore unknown, not demonstrably ineffective.
Evidence: score_progression, benchmark_score, input_activity, executions, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1924

#### Recovery

One start opportunity was recorded at 1.2 s, but it remained unconfirmed; no restart was recorded. The visible Play button persisted in sampled frames. Start/restart effectiveness cannot be established from the trace, but the run did not visibly transition into active play.
Evidence: start_restart_metrics, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:1924

#### Execution

The three fire-only scripts completed and physical inputs were confirmed. They all aimed at the same normalized location and held left mouse for 200 ms; no movement keys were used. No execution has an attributed score or other objective change, so none can be labeled effective or ineffective from outcome evidence. After 1.4 s, a 98.6-second no-input interval required visual review.
Evidence: script_execution, executions, input_activity, gameplay_outcome_metrics

#### Strategic LLM

No strategic requests or responses were recorded. There is no evidence of strategic recommendations, their quality, or contribution to play.
Evidence: strategic_llm, strategic_requests, strategic_performance_metrics, recommendation_freshness_metrics

#### OCR

No OCR regions, recognized failure messages, or failure-message records were supplied. The significant visible instruction is to click Play, move with WASD/arrow keys, and aim and shoot with the mouse; the title-screen text also states the objective is to destroy rival ships and survive. No failure message can be identified.
Evidence: game_context, gameplay_failure_metrics, representative_ocr_messages, gga-1:asteroid_capitalist:4

#### Memory

No strategic memory entries or retained-memory evidence were recorded. Whether any useful memory existed outside the supplied trace is unknown.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. Verify the Play click and confirm an active-game transition before issuing combat actions; if still on the title screen, retry the click at the button center and inspect the resulting frame. (evidence: start_restart_metrics, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24)
2. Once gameplay is confirmed, use movement plus continuous fire and aim at visible rival ships; the supplied instructions specify these controls, but this run provides no tested evidence that the fire-only pattern earns score. (evidence: game_context, executions, score_progression)
3. Add periodic visual/state checks and score/health attribution after actions, especially during long idle periods, so the controller can detect failed starts, deaths, and score-producing actions rather than leaving outcomes unmeasured. (evidence: input_activity, gameplay_outcome_metrics, current_state_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score remained 0; screenshots show floor 1, score/nutrients at or near 0, and the player moving around the same room without reaching stairs. This is consistent with insufficient nutrient collection and no descent, though action-level outcomes cannot be established: 110 actions completed but none had pixel/resource/score outcome assessments. Battery was repeatedly spent, including on idle periods (game rules say every move costs battery; idle cost is uncertain).
Evidence: gga-1:blarglike:4, gga-1:blarglike:132, gga-1:blarglike:244, gga-1:blarglike:356, gga-1:blarglike:488, gga-1:blarglike:680, gga-1:blarglike:988, gga-1:blarglike:1968

#### Recovery

One start was confirmed, but took 43.94 s; a later restart opportunity was initiated but not confirmed, and restart_count was 0. Several restart-labeled arrow inputs were physically completed, but there is no evidence they restarted the game; the documented restart key is R. The screenshots show a running game after the start, so the long start delay is notable, but its cause is unknown.
Evidence: 7ddc021f9e614081adec1ab0386fb201, f4f1b9acf1f34430a5f3e8c84b53b439, gga-1:blarglike:132, gga-1:blarglike:1968

#### Execution

All 110 counted steps completed with no validation, execution, or input mismatch failures. Confirmed actions included single directions, simultaneous two-arrow inputs, and repeated same-direction chunks; none can be labeled effective or ineffective from the supplied execution records because outcome coverage is zero. Long no-input intervals (including 46.8 s at the end) and repeated directional patterns merit review, but their game-state effects are not proven.
Evidence: 01efca9e38e74c4482b0b749ed0ad440, 40dc24fdc0f34eb289d30fd0e5713838, 7eb48fff9e3643fda449afabcc6922b9, input_activity, gameplay_outcome_metrics

#### Strategic LLM

No strategic requests, responses, findings, or recommendations were recorded; strategic contribution and recommendation quality are therefore unknown/not assessable.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR regions, recognized failure messages, or strategically classified messages were recorded. No failure message can be confirmed; the documented battery-end message is game context, not observed OCR evidence.
Evidence: gameplay_failure_metrics, current_state_metrics

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be assessed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Replace undirected/repeated movement with screenshot-grounded navigation: identify nearby flowers/batteries and the stair tile, then route to nutrients and descend before battery depletion. Verify each turn after animation; avoid multi-key combinations unless their semantics are validated. (evidence: gga-1:blarglike:132, gga-1:blarglike:244, gga-1:blarglike:356, gga-1:blarglike:488, gga-1:blarglike:680, gga-1:blarglike:988, input_activity, game_context)
2. Make start/restart handling explicit: begin promptly, and on confirmed game-over press R (not an arbitrary arrow); verify the new run state before proceeding. (evidence: 7ddc021f9e614081adec1ab0386fb201, f4f1b9acf1f34430a5f3e8c84b53b439, game_context)
3. Add correlated before/after state and OCR capture for score, nutrients, battery, floor, and player position. This would distinguish useful movement/resource collection from failed or repeated actions; current outcome assessment coverage is zero despite 110 completed actions. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, current_state_metrics, gameplay_failure_metrics)

### cavebots

**Status:** complete

#### Gameplay

The run did not progress beyond a short opening: the best battle reached 89 seconds, then a restart began a new battle that reached only 3 seconds by the 100-second episode end (final normalized score 0.1483). Screenshots show the Core tunnel and resources still at zero Stone and Iron; later repeated clicks target blocks identified as unreachable or indestructible. No completed buildings or mutant-base destruction are evidenced. Exact action-to-score causality is not established.
Evidence: health-step-291, health-step-296, health-step-311, health-step-316, stop-final, gga-1:cavebots:736, gga-1:cavebots:1988, gga-1:cavebots:1996

#### Recovery

One restart was confirmed, taking about 4.81 seconds. It was initiated after the score had plateaued at 89 seconds; the new battle started from zero and reached only 3 seconds before the run ended. Restart execution succeeded, but there is no evidence that the recovered attempt improved the best score.
Evidence: health-step-291, health-step-296, health-step-316, health-step-326, start-click-play-6fa75a15877b, restart-click-play-d3794cd8b6dc

#### Execution

Input delivery was mostly reliable: 99 steps completed, none were rejected or execution failures, and one terminal action remained unverified. Repeated left-click bursts (including groups of 20) and repeated ArrowDown/W-plus-arrow inputs are documented, but their gameplay effects are unverified. Screenshots provide concrete negative context for some digging: the UI reports “can't dig here” and identifies an “Unreachable block” or “Outer block (indestructible).”
Evidence: step_status_counts, gga-1:cavebots:736, gga-1:cavebots:1988, gga-1:cavebots:1996, d84697f213c44429955b3c43dcfa62b3, 5c2de4ed1acf46b7b4d68d2c206d30fd

#### Strategic LLM

No strategic-LLM requests, responses, or recommendations were recorded, so recommendation quality or contribution cannot be assessed.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR-recognized failure messages or classified failure events were recorded in the metrics. However, supplied screenshots visibly show “can't dig here,” “Unreachable block,” and “Outer block (indestructible),” which are actionable UI feedback. The trace does not establish which exact click produced each message.
Evidence: gameplay_failure_metrics, gga-1:cavebots:736, gga-1:cavebots:1988, gga-1:cavebots:1996

#### Memory

No strategic memory entries were recorded; useful or retained memory therefore cannot be demonstrated.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. After each failed dig or unchanged target, stop repeating that target; use the displayed reachability/material feedback to select an adjacent reachable, diggable block and verify the result before continuing. (evidence: gga-1:cavebots:736, gga-1:cavebots:1988, gga-1:cavebots:1996, input_activity)
2. Prioritize the stated economy-and-defense objective: acquire resources and build generators/turrets/bot factories rather than spending long stretches on unverified clicks and camera movement. Exact viable build locations and costs are not available here, so treat this as a strategic direction, not a confirmed route. (evidence: game_context, gga-1:cavebots:1008, gga-1:cavebots:1236, gga-1:cavebots:1464, gga-1:cavebots:1732)
3. When a battle ends, restart promptly if time permits, but use the fresh attempt to change the failed approach; this restart was quick but yielded only 3 seconds and did not improve the best battle. (evidence: start_restart_metrics, health-step-291, health-step-326)
4. Capture and use before/after state and resource/score checks around repeated action groups; most action outcomes are unassessed, so avoid labeling an input pattern effective solely because it executed or pixels changed. (evidence: gameplay_outcome_metrics, measurement_coverage, objective_indicator_metrics)

### off_line

**Status:** complete

#### Gameplay

The run reached raw score 38 (normalized 0.0487), then stayed at 38 from about 45.4s through the end. Screenshots show the game back at its title screen at 50.2s and later checkpoints; the trace confirms score stagnation, but does not establish why the playfield disappeared or which inputs caused it. The initial active scene is visible at 37.4s, with the line and orange hazards. Outcome attribution is unavailable: 0 of 249 eligible executions were assessed and no score/health/resource deltas were attached to actions.
Evidence: gga-1:off_line:4, gga-1:off_line:748, gga-1:off_line:1004, gga-1:off_line:1992, health-step-226, health-step-231, health-step-496

#### Recovery

Start/restart was mixed: one confirmed start took 17.08s, one confirmed restart took 0.43s, and another restart opportunity was started but unconfirmed. Thus recovery can be quick, but startup was slow and the final attempt lacks confirmation. The gameplay screenshot at 37.4s and title screens thereafter are consistent with an intervening death and return to title, but do not by themselves prove the cause or exact transition.
Evidence: 4d26512920694268bdc0cbe356c0aa79, 81942b56b6994998907a8aa1360c0377, d0f49cb845944cf59c0681ff5c788c10, gga-1:off_line:748, gga-1:off_line:1004

#### Execution

Input delivery was reliable overall: 248 steps completed and were confirmed, with no validation or execution failures; one eligible execution remained unverified at the end. The repeated patterns include short holds of single directions and combinations (often repeated five times), plus idle intervals. Score rose during early play and again around 39–45s, but action-level outcome data is absent, so no particular direction or combination can be called effective or ineffective. Idle periods and repeated inputs without observation should be treated as uncertain, not proven failure.
Evidence: gga-1:off_line:748, gga-1:off_line:1004, e53b9b6ab1a047348dff2c8919ec2bcc, health-step-36, health-step-206, health-step-226

#### Strategic LLM

No strategic requests or responses were recorded; recommendation quality and contribution therefore cannot be assessed. Strategic measurements are empty.

#### OCR

No OCR regions, recognized failure messages, or classified messages were recorded. Specific failure instructions/messages beyond the visible game rules are unknown.

#### Memory

No strategic memory was recorded, so there is no evidence of useful or retained run-specific memory. The visible instructions specify the objective and controls: remain on the green line, collect blue healing squares, avoid orange squares, and steer with arrows; Space starts and restarts.
Evidence: gga-1:off_line:4

#### Prioritized recommendations

1. Add reliable state/failure detection and confirmed restart handling; avoid leaving a restart merely started, and verify the game is active after each attempt. This targets the long start and score plateau, though the precise failure cause is uncertain. (evidence: 4d26512920694268bdc0cbe356c0aa79, d0f49cb845944cf59c0681ff5c788c10, health-step-226, health-step-496)
2. Use frequent visual/state checks to steer toward the green line, prioritize blue healing squares, and avoid orange hazards; shorten or interrupt repeated same-direction holds when state is uncertain. The run contains repeated action batches but no correlated outcome proof, so test these changes rather than assume a specific pattern caused failure. (evidence: gga-1:off_line:748, gga-1:off_line:1004)
3. Instrument action-linked score, health, and before/after state measurements so future runs can identify effective and ineffective controls instead of relying on score timing or pixel changes alone. (evidence: none)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome attribution is the main cross-game gap: execution is usually confirmed, but pixel, score, health, and resource deltas are all zero across the benchmark. This prevents distinguishing productive actions from merely delivered inputs.
- Long start/restart opportunities can remain unconfirmed, and the runs may spend substantial time on menus or idle periods without verifying active play. Cavebots also has a terminal pending action; Blarglike and Off Line each have an unconfirmed recovery opportunity.
- Failure-feedback capture is insufficient: metrics report no OCR/failure records even where Cavebots screenshots visibly show actionable dig failures. Use the visible UI feedback as evidence, but do not claim it caused a particular action outcome.

### Game-specific problems

- Asteroid Capitalist: normalized score stayed at 0; screenshots show the title/menu through the late run. The start remained unconfirmed and only three fire-only actions were delivered. This is primarily a failure to establish gameplay, not evidence that firing itself is ineffective. [gga-1:asteroid_capitalist:4] [gga-1:asteroid_capitalist:1924]
- Blarglike: score ended at 0 after a confirmed but slow start. Screenshots show movement around floor 1 without stair descent; action outcomes are unmeasured, so nutrient collection failure is a plausible interpretation rather than proven causality. [7ddc021f9e614081adec1ab0386fb201] [gga-1:blarglike:132] [gga-1:blarglike:1968]
- Cavebots: best battle plateaued at raw 89 before a restart; the restarted attempt reached only 3 seconds, final normalized score 0.1483. Visible 'unreachable'/'indestructible' feedback makes repeated targeting of those blocks a clear strategy to stop, though exact click causality is not established. [health-step-291] [health-step-326] [gga-1:cavebots:1988] [gga-1:cavebots:1996]
- Off Line: raw score reached 38 and then stagnated for most of the episode. Later screenshots show the title screen, but the trace does not prove why the playfield disappeared. [health-step-226] [health-step-496] [gga-1:off_line:1004]

### Transferable gameplay knowledge

- Treat menu-to-game transition as a verified state, not an assumed result of a start input; once started, confirm active play before spending the remaining episode on gameplay actions. [gga-1:asteroid_capitalist:4] [gga-1:asteroid_capitalist:24]
- Use short, observation-grounded action batches and reassess when progress stalls; successful physical execution alone does not establish gameplay value. [measurement_coverage]
- Use explicit game feedback to change tactics: stop selecting blocks marked unreachable or indestructible. [gga-1:cavebots:1988] [gga-1:cavebots:1996]
- Honor each game's stated controls and objectives: Blarglike needs resource collection and descent; Cavebots needs an economy/defense path; Off Line requires line-following, healing pickup collection, and hazard avoidance; Asteroid Capitalist requires movement and aiming/shooting. These are objective-level directions, not validated winning strategies. [game_context] [gga-1:off_line:4]

### Script consolidation decisions

- Consolidate duplicated directional and click scripts into parameterized action primitives (input set, target, duration), retaining game-specific policy and control mapping. Blarglike and Off Line contain many repeated short directional variants; Cavebots has many coordinate-specific click variants. [script_execution_counts]
- Keep lifecycle scripts separate from gameplay primitives and require post-action state confirmation. Restart/start inputs differ by game, and Blarglike's documented restart key is R while Off Line uses Space. [game_context] [start_restart_metrics]
- Do not promote the observed repeated-input patterns as reusable successful macros: no action-linked outcome evidence supports them. Retain only as test candidates pending measured validation. [measurement_coverage]

### Prioritized recommendations

- P1 — Fix the score-measurement loop: correlate each action or short batch with before/after score, health, resources, and state; capture OCR/UI failure feedback. This applies across all four games and removes the largest uncertainty blocking score optimization. [measurement_coverage] [gameplay_outcome_metrics]
- P2 — Add lifecycle gating: verify active gameplay after start, verify restart completion, and resume only after a confirmed playable state. This directly targets Asteroid Capitalist's zero-score menu run and the unconfirmed recoveries elsewhere. [gga-1:asteroid_capitalist:1924] [f4f1b9acf1f34430a5f3e8c84b53b439] [d0f49cb845944cf59c0681ff5c788c10]
- P3 — Replace blind/repeated actions with feedback-driven policies: route Blarglike toward resources and stairs; in Cavebots switch targets after reachability/material rejection and prioritize resource/build objectives; in Off Line steer based on line, pickups, and hazards; in Asteroid Capitalist test movement-plus-aim/fire only after active play is confirmed. [gga-1:blarglike:488] [gga-1:cavebots:1988] [gga-1:off_line:748] [game_context]
- P4 — Use the Cavebots restart plateau as a policy-change trigger, not merely a reset trigger; the restart succeeded but the new attempt did not improve the best battle. [health-step-291] [health-step-326]
- P5 — Parameterize and deduplicate the high-volume action scripts for maintainability, but prioritize state verification and gameplay policy over script cleanup because consolidation alone is unlikely to raise scores. [script_execution_counts]

## Deterministic evidence and metrics

## asteroid_capitalist — v334-20261222_225104-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v334-20261222_225104-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 18 change(s) across Battery: 6 increased and 12 decreased; maximum values changed in 0 reading(s); 18 change(s) overlap verified script executions. Progress attribution: 0 passive, 17 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## cavebots — v334-20261222_225104-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy, Stone: 10 increased and 0 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 2 action-associated, and 8 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## off_line — v334-20261222_225104-gcastarter_r01_04_off_line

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
| blarglike | 43.94s | N/A | 43.94s | 1 | 1 |
| cavebots | N/A | 4.81s | 4.81s | 1 | 0 |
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
