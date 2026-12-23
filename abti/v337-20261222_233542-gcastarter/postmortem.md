# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $330 by about 53 s, then stayed flat through 99 s. Screens show enemies and projectiles during play, but they do not establish which actions caused kills; outcome attribution is unavailable. The run ended at the results/menu screen. Low normalized score (0.0573) and the long plateau are the main gameplay problems.
Evidence: health-step-256, health-step-436, gga-1:asteroid_capitalist:1132, gga-1:asteroid_capitalist:1328

#### Recovery

The initial Play action is visually consistent with starting the game, but start metrics report one started and zero confirmed opportunities. A later Play click intended to restart remained pending/unverified; no successful restart is established. Thus the run appears to have one play segment, not a confirmed restart.
Evidence: b752d28c628e4daab95babf4597164ec, 6d33120a404246b19072b34a04596bc5, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1328

#### Execution

Execution reliability was strong: 176 steps completed, zero validation or execution failures, and 452 confirmed input observations. Repeated left-fire actions and varied WASD/arrow movement were physically executed. Their per-action effectiveness cannot be classified because outcome assessment and score/health deltas per execution are absent. Late movement and firing occurred during the score plateau, but causality is unknown.
Evidence: step_status_counts, input_activity, gameplay_outcome_metrics, score_progression, gga-1:asteroid_capitalist:1132

#### Strategic LLM

Strategic support was unreliable and its contribution cannot be demonstrated: 12 requests produced 9 responses, 2 HTTP 502 failures, and 1 unanswered request; no strategic findings, request-to-execution correlations, or freshness measurements were recorded.
Evidence: strategic_llm, recommendation_freshness_metrics

#### OCR

No OCR-recognized or detected failure messages were recorded. The screenshots show the result text “Congratulations, you earned $330” and Play on the menu, but no failure message; absence of OCR evidence does not rule out unobserved messages.
Evidence: gameplay_failure_metrics, gga-1:asteroid_capitalist:1328, gga-1:asteroid_capitalist:1984

#### Memory

No strategic memory entries were supplied, so usefulness or retention cannot be assessed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Add score- and health-aware feedback to action selection; when score stalls, re-observe the scene and change aim/movement rather than repeating unverified patterns. Test whether this breaks the 53–99 s plateau. (evidence: score_progression, gameplay_outcome_metrics, input_activity)
2. Improve target-directed aiming and sustained fire against visible rival ships; evaluate action batches against subsequent score changes before treating a pattern as effective. (evidence: gga-1:asteroid_capitalist:396, gga-1:asteroid_capitalist:1132, gameplay_outcome_metrics)
3. Verify the initial start and any restart by checking the resulting game state; do not count a pending click as a successful restart. (evidence: start_restart_metrics, b752d28c628e4daab95babf4597164ec, 6d33120a404246b19072b34a04596bc5)
4. Harden strategic-request handling or use a timely fallback after 502/unanswered calls; capture recommendation-to-action links so contribution can be assessed. (evidence: strategic_llm, recommendation_freshness_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score remained 0 overall; screenshots show floor 1 and score 1 briefly around 4.2–24.2 s, then score returned to 0 by 25.6 s. Nutrients stayed at 1 and no descent was evidenced. Inputs were physically confirmed, but action outcomes are unassessed: trace has no pixel/score/resource outcome coverage. Repeated directions and diagonal simultaneous-key inputs were used; simultaneous keys may not yield reliable single-grid steps, but their effect is uncertain.
Evidence: score_progression, benchmark_score, gameplay_outcome_metrics, input_activity, gga-1:blarglike:148, gga-1:blarglike:212, gga-1:blarglike:276

#### Recovery

One start opportunity was marked started at 1.4 s but unconfirmed; start/restart metrics record zero confirmed starts/restarts. Later R and directional recovery-labeled inputs were physically executed, but restart effectiveness is unknown. The final screenshot shows a reset-looking board with battery 50/50, floor 1, score 0; do not attribute this solely to R because intervening actions and sparse state evidence prevent causal confirmation.
Evidence: start_restart_metrics, script_execution, gga-1:blarglike:1980

#### Execution

Execution was mechanically reliable: 59/59 eligible steps completed and physically confirmed, with no validation or execution failures. Effectiveness cannot be established because no execution has a measured pixel, score, health, or resource change; 59 before/after screenshot pairs exist but were not outcome-reviewed. Long no-input intervals followed 25.4 s, and repeated directional actions occurred without correlated result assessment.
Evidence: script_execution, gameplay_outcome_metrics, input_activity

#### Strategic LLM

14/14 strategic requests received terminal responses, with no failures, timeouts, or invalid responses; mean latency was about 1.02 s (p95 4.42 s). No strategic findings, requests, or execution correlations were supplied, so recommendation quality or contribution to score is unknown.
Evidence: strategic_llm, strategic_performance_metrics, strategic_requests

#### OCR

No OCR text regions, recognized failure messages, or strategically classified messages were recorded. Significant instruction visible at start: press any key to begin. Game context states each move, including wall bumps, consumes battery; reach stairs after gathering nutrients. No failure message was captured, so failure cause is unknown.
Evidence: gameplay_failure_metrics, gga-1:blarglike:4, game_context

#### Memory

No strategic memory entries were supplied; useful or retained memory cannot be assessed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Replace repeated/open-loop directional and simultaneous-arrow input with screenshot-grounded, one-step navigation: identify player, walls, flowers/batteries, and stairs; act, wait for animation, then re-observe. Avoid wall bumps because every move costs battery. (evidence: input_activity, game_context, gameplay_outcome_metrics)
2. Add outcome instrumentation/review for each action (position/pixel, battery, nutrients, floor, score) and verify start/restart state before continuing; stop and replan when progress is absent. (evidence: gameplay_outcome_metrics, current_state_metrics, start_restart_metrics, script_execution)
3. Prioritize collecting nutrients and reaching stairs before battery depletion; optimize for floor advancement because score is floor × nutrients gathered. Current evidence shows floor 1 and only 1 nutrient in sampled mid-run views, with no evidenced descent. (evidence: game_context, gga-1:blarglike:148, gga-1:blarglike:212, gga-1:blarglike:276)

### cavebots

**Status:** complete

#### Gameplay

Very low outcome: best battle survival reached 89 s (normalized 0.1483); by the end, the new battle had only reached 3 s. The run repeatedly clicked and scrolled but never evidenced sustained expansion, construction, or defense; resources shown remain Iron 0 and Stone 0. Outcome attribution is largely unavailable, so particular actions cannot reliably be labeled effective or ineffective. Cave visuals show a narrow existing tunnel and later unreachable-block / can't-dig-here feedback, suggesting the repeated digging attempts did not reliably open a path.
Evidence: health-step-281, stop-final, gga-1:cavebots:4, gga-1:cavebots:956, gga-1:cavebots:1196, gga-1:cavebots:1988, gga-1:cavebots:1996

#### Recovery

One restart was confirmed, taking about 5.07 s; it occurred late, after the best score had plateaued at 89 s. The PLAY click completed, and the score then rose from 0 to 3, confirming a new battle started, but there is no evidence it improved the best score. Initial start timing is unavailable.
Evidence: health-step-281, health-step-301, stop-final, 8f776a558f9841e8a1b7f13626c553ed

#### Execution

Execution delivery was mostly reliable: 108 completed confirmed steps, no validation or execution failures, and one final unverified pending click. Repeated left-click chunks (20, 10, and 11 clicks in several intervals) and repeated directional-key chunks occurred, but outcomes were not assessed: zero eligible executions have assessed outcomes, and no resource/health/score changes are linked to individual actions. Thus no action pattern can be called demonstrably effective; repeated clicks at invalid/unreachable targets are a plausible ineffective pattern, not a proven per-action attribution.
Evidence: gga-1:cavebots:12, gga-1:cavebots:20, gga-1:cavebots:1196, gga-1:cavebots:1988, gga-1:cavebots:1996

#### Strategic LLM

The sole strategic request failed with HTTP 502 and produced no response or findings. Strategic recommendation quality or contribution therefore cannot be evaluated; the run appears to have proceeded without usable strategic advice.
Evidence: 14cd37166fad41a4a8340652d4b53eb4

#### OCR

No OCR-recognized failure messages or classified failure events were recorded. Screenshots visibly show “Error: can't dig here” and “Unreachable block” at later observations; these are important in-game feedback, but the trace does not establish which click caused them. No other failure message is evidenced.
Evidence: gga-1:cavebots:1196, gga-1:cavebots:1452, gga-1:cavebots:1988

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be established. The visible contextual hint says to hover for hints, and the cave-area tooltip indicates right-click moves there; whether these instructions were noticed or retained is unknown.
Evidence: gga-1:cavebots:4, gga-1:cavebots:956

#### Prioritized recommendations

1. Replace blind/repeated clicks with feedback-gated digging: select reachable blocks adjacent to open ground, check the target tooltip and visible error after each attempt, and reposition the Core with right-click when the target is unreachable. Then verify that the tunnel advances before repeating. (evidence: gga-1:cavebots:956, gga-1:cavebots:1196, gga-1:cavebots:1988)
2. Use the opened route to prioritize the stated score objective: build generators, turrets, and bot factories, then maintain defenses against eastern attacks. Confirm construction/resource changes rather than assuming key presses worked; Iron and Stone remain at zero in sampled screenshots. (evidence: gga-1:cavebots:4, gga-1:cavebots:700, gga-1:cavebots:956)
3. On defeat, restart promptly and treat the new battle as a fresh attempt; the confirmed restart took about 5 s but happened only after the prior battle's score had plateaued. Optimize the next battle rather than spending late-run actions on unverified repeated inputs. (evidence: health-step-281, health-step-301, stop-final)
4. Restore or retry the strategic service and require a usable response before relying on it; this run's only request failed, leaving no assessable recommendation contribution. (evidence: 14cd37166fad41a4a8340652d4b53eb4)
5. Add correlated before/after state and OCR checks to action assessment so future runs can distinguish productive digging/building from repeated invalid actions; current outcome labels and failure-message counts are empty despite visible feedback. (evidence: gga-1:cavebots:1196, gga-1:cavebots:1988)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0602); score repeatedly resets after short runs, with visible run scores topping at 47. The car is often centered on the green line in sampled late-game frames, but durability/health or survival is poor. Action outcomes are not deterministically attributed, so specific controls cannot be labeled effective or ineffective with confidence.
Evidence: gga-1:off_line:4, gga-1:off_line:820, gga-1:off_line:968, gga-1:off_line:1620, gga-1:off_line:1988, gga-1:off_line:1996

#### Recovery

One start and six confirmed restarts; the initial start took 17.1s and confirmed restarts averaged 8.4s (1.4–16.0s). Six of seven restart opportunities were confirmed; one remained unconfirmed near the end. Repeated restart cycles restored play but consumed substantial time and yielded short scoring runs; the trace does not establish whether input delay or state recognition caused the long waits.
Evidence: 91129cb045cb41e69be23e931f7fdb76, 2a4b4102edc1403c8317b9428a8fb19d, 310b8365ff554e76bda4cf7ac385dcec, f3ff35b2e2a045a1a2233cbf4872d1a2

#### Execution

Execution was mostly reliable: 140 completed steps, zero validation or execution failures, and 137/138 eligible executions had confirmed physical input; one final ArrowDown execution was unverified. The trace shows repeated 200ms directional inputs, prolonged ArrowDown and ArrowLeft patterns, several idle actions, and a two-step left/right script. However, no eligible actions had assessed outcomes or score/health/resource-change evidence, so effective versus ineffective patterns remain unknown. Score jumps and resets are observed but cannot be causally assigned to particular actions.
Evidence: 3da728e74ac54e4b89357ad510471ad3, 411ccca96e134b63b908cb15be0a56cd, a80baba418a6402b9d7553f9d57f963f, gga-1:off_line:1208, gga-1:off_line:1620

#### Strategic LLM

16 requests yielded 10 responses, with 15 terminal and one unanswered; response latency averaged 1.90s (p95 3.07s). The first recommendation to idle relied on a 17.8s-old observation with its source screenshot unavailable, then was repeated across four idle executions. A later generated left/right nudge script was executed three times, but no correlated action outcomes establish contribution. Recommendation freshness and score impact are therefore uncertain; the stale idle recommendation appears poorly grounded for a dynamic game.
Evidence: 78d11d099309438598c71ad39fd59ab9, ddc86a4c9b194bf7bd43803fde049230, 411ccca96e134b63b908cb15be0a56cd, a80baba418a6402b9d7553f9d57f963f

#### OCR

No OCR text regions, recognized failure messages, or strategically classified messages were recorded. Screenshots show the title-screen instructions: stay on the green line, collect blue squares to increase health, and avoid orange squares because they drain health quickly. No failure message can be reported from the supplied OCR evidence.
Evidence: gga-1:off_line:4

#### Memory

The strategic context retained the core mechanics and a claim that the player was on-line, but repeated this older interpretation into a later recommendation despite intervening trace evidence and unavailable screenshot context. The later memory advised small alternating nudges around the line; its usefulness and retention benefit are unverified because outcomes were not assessed.
Evidence: 78d11d099309438598c71ad39fd59ab9, ddc86a4c9b194bf7bd43803fde049230

#### Prioritized recommendations

1. Replace long blind/repeated steering with frequent visual state checks and short corrective inputs, explicitly tracking player-to-line alignment and health; retain an action only when subsequent evidence supports it. This targets the dominant score loss, while acknowledging action causality is not established here. (evidence: gga-1:off_line:968, gga-1:off_line:1208, gga-1:off_line:1620, gga-1:off_line:1988, gga-1:off_line:1996)
2. Improve restart detection and issue Space promptly once a death/game-over state is confirmed; reduce the long start/restart waits and avoid leaving a restart unconfirmed at episode end. (evidence: 91129cb045cb41e69be23e931f7fdb76, 310b8365ff554e76bda4cf7ac385dcec, f3ff35b2e2a045a1a2233cbf4872d1a2)
3. Do not repeat idle or reuse stale spatial advice without a fresh screenshot. Reassess the scene after each short action and verify whether the player remains on the line and whether hazards are approaching. (evidence: 78d11d099309438598c71ad39fd59ab9, ddc86a4c9b194bf7bd43803fde049230)
4. Collect before/after score, health, and screenshot evidence per action so effective and ineffective patterns can be distinguished instead of inferred from score timing or pixels alone. (evidence: execution, gameplay_outcome_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is the primary cross-game gap: all four games have zero coverage for pixel, score, health, or resource change per eligible execution, leaving action effectiveness and recommendation impact untestable (evidence: benchmark_results[].measurement_coverage; gameplay_outcome_metrics).
- Recovery state is inconsistently confirmed: initial starts are unconfirmed in Asteroid Capitalist and Blarglike, while Off Line has one unconfirmed recovery and slow starts/restarts; pending inputs also appear at episode ends (evidence: start_restart_metrics; 6d33120a404246b19072b34a04596bc5; 3da728e74ac54e4b89357ad510471ad3).
- Strategic support lacks dependable, fresh, attributable advice: HTTP 502s in Asteroid Capitalist and Cavebots, unanswered requests in Asteroid Capitalist and Off Line, and no request-to-execution correlations across games (evidence: strategic_llm; recommendation_freshness_metrics; 14cd37166fad41a4a8340652d4b53eb4).
- OCR/failure telemetry misses visible in-game feedback: Cavebots screenshots show invalid-dig messages, but deterministic failure-message counts are zero (evidence: gga-1:cavebots:1196; gga-1:cavebots:1988; gameplay_failure_metrics).

### Game-specific problems

- Asteroid Capitalist: score stalls at 330 by ~53 s through 99 s (normalized 0.0573); late fire/movement cannot be credited as productive. Improve score-triggered replanning and target tracking rather than continuing the same unverified pattern (evidence: score_progression; health-step-256; health-step-436).
- Blarglike: normalized score is zero; sampled state stays at floor 1 with one nutrient and no evidenced descent. Directional churn—including diagonal simultaneous inputs—does not establish navigation progress; use grid-step observation and battery-aware route planning (evidence: benchmark_score; gga-1:blarglike:148; gga-1:blarglike:276; game_context).
- Cavebots: best battle survival reaches 89 s, then a late restart only reaches 3 s; sampled resources remain Iron 0 and Stone 0. Repeated digging at unreachable/invalid targets is a likely failure mode, but action causality is unproven; verify each dig and prioritize opening a route then building (evidence: health-step-281; stop-final; gga-1:cavebots:1196; gga-1:cavebots:1988; gga-1:cavebots:956).
- Off Line: normalized score is 0.0602 with short scoring runs and repeated resets; seven confirmed start/restart cycles average 8.4 s for restarts. Long open-loop steering and stale idle advice should give way to fresh, short corrections and prompt recovery (evidence: benchmark_score; lifecycle_and_recovery; ddc86a4c9b194bf7bd43803fde049230; 78d11d099309438598c71ad39fd59ab9).

### Transferable gameplay knowledge

- Use a closed-loop action cadence: inspect a fresh scene, make a short control, then verify state/progress before repeating. This is especially important where movement has resource costs (Blarglike) or targets can be unreachable (Cavebots) (evidence: game_context; gga-1:cavebots:956; gga-1:cavebots:1196).
- Treat score plateaus, resets, and recovery as replanning signals—not proof that the preceding action caused them. Confirm progress through state deltas before promoting an action pattern (evidence: score_progression; gameplay_outcome_metrics).
- Preserve each game’s explicit mechanics: Blarglike moves consume battery and score depends on floor × nutrients; Off Line rewards staying on the green line, collecting blue health squares, and avoiding orange hazards; Cavebots hints identify right-click movement and a build/defend objective (evidence: game_context; gga-1:off_line:4; gga-1:cavebots:4; gga-1:cavebots:956).

### Script consolidation decisions

- Consolidate the many nearly identical one-step key/click variants into parameterized primitives (direction, duration, target coordinate) plus a small set of game-specific policies; keep input execution distinct from the logic that decides when/how to use it (evidence: script_execution_counts.verified_steps across games).
- Keep `stay_on_line` as an experimental Off Line macro, not a proven reusable strategy: it was selected three times, but its impact on score/health was not measured (evidence: script_changes; 411ccca96e134b63b908cb15be0a56cd).
- Retain explicit lifecycle actions only as separate, state-verified routines; do not merge start/restart with ordinary movement or treat pending clicks as successful recovery (evidence: lifecycle_and_recovery; 6d33120a404246b19072b34a04596bc5; 8f776a558f9841e8a1b7f13626c553ed).

### Prioritized recommendations

- P1 — Add per-action before/after outcome capture and correlation: score, health/resources, relevant state and screenshot; include OCR feedback. This unlocks reliable attribution and should prevent repeated unproductive actions (evidence: measurement_coverage; gameplay_outcome_metrics; gga-1:cavebots:1196).
- P2 — Replace open-loop repetition with progress-gated control. Re-observe and replan on plateaus/resets; use one-step navigation in Blarglike, reachable-target digging in Cavebots, target-aware fire/movement in Asteroid Capitalist, and short line corrections in Off Line (evidence: score_progression; game_context; gga-1:cavebots:956; gga-1:off_line:968).
- P3 — Make lifecycle handling state-confirmed and time-efficient: verify start/restart screens, retry or fallback when pending, and avoid spending large portions of Off Line runs waiting for recovery (evidence: start_restart_metrics; lifecycle_and_recovery; 6d33120a404246b19072b34a04596bc5; 310b8365ff554e76bda4cf7ac385dcec).
- P4 — Require fresh evidence for spatial advice and action correlation; use a timely fallback on strategic-service failures instead of stale advice or idle repetition (evidence: recommendation_freshness_metrics; ddc86a4c9b194bf7bd43803fde049230; 14cd37166fad41a4a8340652d4b53eb4).
- P5 — After mechanics and measurement fixes, run controlled action-batch comparisons against score progression. Prioritize raising Blarglike and Asteroid Capitalist from near-zero normalized scores, then improve Off Line survival and Cavebots resource/build progress; do not claim causal gains from these single runs (evidence: benchmark_score).

## Deterministic evidence and metrics

## asteroid_capitalist — v337-20261222_233542-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v337-20261222_233542-gcastarter_r01_02_blarglike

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

## cavebots — v337-20261222_233542-gcastarter_r01_03_cavebots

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

## off_line — v337-20261222_233542-gcastarter_r01_04_off_line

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

- Average findings length: 72.5 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | N/A | N/A | N/A | 0 | 1 |
| cavebots | N/A | 5.07s | 5.07s | 1 | 0 |
| off_line | 17.07s | 8.44s | 9.68s | 7 | 1 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0477 | 10.2755 | 10.2755 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0374 | 10.0897 | 10.0897 | 13 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 10.2396 | 22.3233 | 22.3233 | 14 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
