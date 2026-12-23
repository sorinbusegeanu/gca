# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Final score was $620 (normalized 0.108). Score stayed at $0 through 59.8 s, first rose at 61.2 s, then climbed in bursts to $620 by 100 s. This indicates a very long unproductive opening and modest late scoring. Deterministic outcome attribution is unavailable (0 assessed executions); specific action efficacy therefore remains uncertain. Later screenshots show the player firing amid enemy ships and hazards, but pixel changes alone do not establish which actions caused kills.
Evidence: health-step-1, health-step-221, health-step-226, health-step-356, stop-final, gga-1:asteroid_capitalist:1744, gga-1:asteroid_capitalist:1988

#### Recovery

One start was confirmed, averaging 56.3 s from opportunity start to confirmation; no restart occurred. The sampled early screenshots still show the Play menu at 0.2, 5.4, 18.8, 32.0, and 47.0 s, so the delay was largely spent before gameplay began. Whether this reflects slow start logic or missed/ineffective clicks is uncertain. No loss/menu return is evidenced, so restart effectiveness cannot be assessed.
Evidence: 8f3f3d1c1da64c5c805b9645c17a880c, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:108, gga-1:asteroid_capitalist:376, gga-1:asteroid_capitalist:640, gga-1:asteroid_capitalist:940

#### Execution

54 scripted steps completed, but four proposed scripts were rejected by validation; no execution failures were counted. Repeated key-only movement, stationary fire, and fixed-position clicks were used, with no confirmed per-execution score/health/resource deltas and no assessed effective/ineffective outcomes. Later fire-and-move scripts were executed, but their contribution cannot be isolated. One final execution was unverified.
Evidence: aim_and_fire, fly-down-fire, fly-right-fire, fly-up-fire, 0eb5b0e4324249f68ae46ba0c86757ac, 520b81fa9dcf483e8d0b09462aaf93d5, 7af37318778c44b689e183ec90ebb0ab, 2c3ff55291554523b94c824437352d76

#### Strategic LLM

12 requests yielded 6 responses, 4 failures and 1 unanswered; successful latency averaged 6.81 s (p95 8.68 s). Four failures were HTTP 502s. Recommendations were broadly relevant—aim toward enemies, fire, and maneuver—but sometimes contradicted available evidence: one finding claimed no kills while later state described $150 and explosions; another reported $320 while the screenshot-derived score progression is $280 near 75 s. A later recommendation reused a source frame from 66.6 s at selections around 78–80.6 s, and the source screenshot for one response was unavailable. Contribution to score is not attributable from these records.
Evidence: 038d4d90c4c948908f94039b20f6d598, 58ed61760f474b4881a9dbe0383d3173, 79f0185601894ff7a3cd780dfcd2d03d, a43ffcec86524687ad62012cdd023141, 992da26e3b2c4457b20bc40e32541094, health-step-276

#### OCR

No OCR-recognized or detected failure messages; failure-message metrics are zero. No significant action/error message can therefore be reported. This is absence of recorded OCR evidence, not proof that the game displayed no messages.
Evidence: gameplay_failure_metrics, current_state_metrics

#### Memory

Strategic memory retained useful mechanics and context (score is bounty from opposing ships; WASD/arrows, mouse aim, hold left fire), and later described enemy clusters and lives. However, its own state summaries drifted or conflicted with deterministic score timing, and one explicitly reasoned from pixel change despite no score change. Memory usefulness was mixed; no evidence establishes that it improved outcomes.
Evidence: strategic_memory, game_context, health-step-226, health-step-276

#### Prioritized recommendations

1. Reduce time to first gameplay: verify the Play click promptly against a changed lifecycle/screen, retry if the menu remains, and avoid spending ~56 s before confirmed start. This is the clearest recoverable score opportunity. (evidence: 8f3f3d1c1da64c5c805b9645c17a880c, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:940)
2. Replace long repetitive blind actions with short aim-and-fire/maneuver trials, then check score and lives after each. Preserve combinations that coincide with verified score gains; do not infer success from pixel movement alone. (evidence: gameplay_outcome_metrics, measurement_coverage, health-step-226, health-step-356)
3. Require strategic summaries to reconcile score/lives against the latest deterministic state and refresh spatial targets before executing recommendations; avoid replaying stale fixed-direction scripts when enemy position changes. (evidence: 58ed61760f474b4881a9dbe0383d3173, a43ffcec86524687ad62012cdd023141, strategic_memory, recommendation_freshness_metrics)
4. Improve strategic service reliability and usable latency: investigate the four HTTP 502s and unanswered request, and keep gameplay moving with a validated fallback rather than waiting on slow recommendations. (evidence: strategic_llm, 10dba677a4a64dc2a80b3383660a00b4, 586ae705b5b84e8eb0f8b026aa549b4e, 34bc545c0cb74d9dbd267ccaf06a690c, 00d49c8980d24c79895ae930cde4c6a3)
5. Fix or simplify invalid script proposals before gameplay so useful directional actions are not rejected; retain only scripts that pass validation and have measurable score/survival evidence. (evidence: script_changes, aim_and_fire, fly-down-fire, fly-right-fire, fly-up-fire)

### blarglike

**Status:** complete

#### Gameplay

Score stalled at 1 (Floor 1, Nutrients 1) throughout; no descent or nutrient increase is evidenced. Battery fell repeatedly, including during direction repeats and idle spans. Despite movement, the run spent its budget without converting exploration into score. Effectiveness cannot be assigned per action: no executions were outcome-assessed, and pixel changes alone do not establish progress. Repeated directional inputs—especially Right and Left—are candidates for waste, but whether they bumped walls is uncertain.
Evidence: gga-1:blarglike:4, gga-1:blarglike:516, gga-1:blarglike:808, gga-1:blarglike:1420, gga-1:blarglike:1700, gga-1:blarglike:1996

#### Recovery

Start and restart were both confirmed; average start latency was 2.66 s and restart latency 9.91 s. Restart was slower, but its effectiveness in improving the run is uncertain: score remained 1 afterward. Four exploratory scripts were rejected during validation; no execution failures were recorded. End-state/recovery messaging was not captured by OCR, so mission-end text or an attempted restart cannot be confirmed.
Evidence: 272cee54532044109d0f1718505142f3, 66680f9b384749d4a335230227fdd1fe

#### Execution

Physical execution was largely reliable (99 completed steps; no mismatches or failures), but action quality was poor or unverifiable. The trace shows long same-direction bursts and combined-direction inputs, while each move—including wall bumps—costs battery. Idle periods also consumed time without evidenced score progress. Deterministic metrics associate 64 negative versus 6 positive Battery changes; attribution to particular inputs is mostly action-associated but does not establish which moves were wasteful.
Evidence: 02734819286843d0a3ec6f0db1948f12, step_status_counts, input_activity, objective_indicator_metrics, gga-1:blarglike:904

#### Strategic LLM

Strategic advice correctly identified score as floor × nutrients, the need to conserve battery, and the general value of collecting flowers/batteries then descending. However, recommendations were often generic, repeated, or stale; one request sourced at 7.6 s continued to be executed through 15.8 s. A later request used a missing source screenshot, and the final generated explore pattern was unverified. Contribution to score is not established; the score stayed at 1. Response latency averaged 7.38 s across 14 responses, with 1 unanswered request.
Evidence: 89a6cdd6de034ec49020ed4108a2af4f, caa770acb1ec4436b1f3feffd54165f1, de47e978755f4a3f8ee6a6d01612b7b1, 4739a03c69f64efe9d32c8873c3445e5, strategic_performance_metrics

#### OCR

No OCR-recognized failure messages or failure-message classifications were recorded. Screenshots show status values such as Battery, Nutrients, Floor and Score, but the supplied OCR metrics do not support additional recognized instructions or failure text. Whether a terminal message appeared is unknown.
Evidence: gameplay_failure_metrics, gga-1:blarglike:1996

#### Memory

Strategic memory retained useful mechanics and the score/resource priorities, but did not reliably preserve current state: successive findings conflict on player position, battery, and stair location, and some scripts were selected from old observations. This likely reduced usefulness; causal impact on score cannot be isolated. The final strategic-memory record is incomplete in the supplied excerpt, so its retained final state is uncertain.
Evidence: 89a6cdd6de034ec49020ed4108a2af4f, caa770acb1ec4436b1f3feffd54165f1, 476e742da7e442e48c3f5d8addae373f, 7db0075da6764c56a0fb794b999074c6

#### Prioritized recommendations

1. Replace blind repeated-direction exploration with a fresh-state, one-step feedback loop: identify player and nearest target, move once, verify position/resource change, and stop repeating a direction after no useful result. This targets battery waste and the score plateau. (evidence: input_activity, objective_indicator_metrics, gga-1:blarglike:516, gga-1:blarglike:1996)
2. Track battery and route cost explicitly. Prioritize reachable batteries when needed, collect flowers along the route, and descend only when the expected nutrient gain justifies the movement cost; avoid wall bumps and unnecessary idle calls. (evidence: gga-1:blarglike:516, gga-1:blarglike:808, objective_indicator_metrics)
3. Refresh strategic recommendations from current screenshots/state, enforce freshness before execution, and avoid repeating the same recommendation batch across many steps without reassessment. (evidence: 89a6cdd6de034ec49020ed4108a2af4f, de47e978755f4a3f8ee6a6d01612b7b1, 7db0075da6764c56a0fb794b999074c6)
4. Reduce restart latency and verify restart outcome with a fresh observation before resuming; current trace confirms restart input but not that restarting improved gameplay. (evidence: 66680f9b384749d4a335230227fdd1fe, 25f742878b2d4574aa14222f1056291b)

### cavebots

**Status:** complete

#### Gameplay

Very poor objective progress: score ended at 99/600 seconds (0.165 normalized), with no recorded win. The run spent most of its time digging repeatedly at fixed coordinates despite no iron gain and only one stone; screenshots show the Core moved out into exposed forest while mutant units were present. Outcome attribution is unavailable, so specific actions cannot be labeled definitively effective or ineffective from pixel changes alone.
Evidence: gga-1:cavebots:4, gga-1:cavebots:644, gga-1:cavebots:872, gga-1:cavebots:1972

#### Recovery

Start/restart metrics report zero starts and restarts, with no recorded battle-start or defeat/restart confirmation. Thus start/restart effectiveness is unknown; the evidence does not establish that PLAY was opened or a battle was restarted.
Evidence: gga-1:cavebots:4

#### Execution

Execution delivery was mostly reliable (87 completed, 1 unverified; no execution failures), but 9 proposed scripts failed validation. Repeated fixed-position digging and scrolling occupied substantial time; the trace lacks per-action outcome assessment, so physical completion should not be mistaken for gameplay success. A single scroll action visibly changed the view, but that alone does not establish objective progress.
Evidence: 9e552fed3d944d4bd?, bd30aa4768874eafb7a80a1d7a449071, 4fdff585f0c848a789ede03b90b679af

#### Strategic LLM

Strategic guidance was slow (11 responses; mean 7.20 s, p95 8.50 s) and often internally inconsistent or stale: it alternated eastward digging, moving into forest, and later digging west, while repeating fixed targets after reported unreachable/indestructible-block failures. Some useful mechanics were identified (adjacency requirement, build hotkeys, forest movement hint), but recommendations did not reliably convert them into resource acquisition or defense. One request was unanswered.
Evidence: f75e9f263680401fbccc777ce60a610a, c7b1bed53bcf4e4ea6484603f46733c7, 6f3d1537cd554124962e4dfc6f059d3c, d5c72bf39aae43cb8d30843aaa660ee9

#### OCR

No OCR-recognized failure messages were recorded in the structured metrics. Strategic notes report errors including “can't dig here,” “Outer block (indestructible),” and “Unreachable block,” but these are not corroborated by OCR evidence here. Treat those messages and interpretations as uncertain; no failure count or target-coordinate assessment is available.
Evidence: c0fbc6075ccb4e4d859fe2b5a675b6e4, 6f3d1537cd554124962e4dfc6f059d3c, cdb97e17ab89487eabbfbea0f0847696

#### Memory

The retained strategic context contains useful mechanics—left-click digging is adjacency-limited, Q/W/E/R build, and RMB moves the Core—and the early resource baseline. However, later findings contradict earlier Core-location/direction assumptions and continue repeating failed coordinates; memory was therefore only partly useful and appears insufficiently updated. No persistent transferable memory outcome is specified, so retention beyond this run is unknown.
Evidence: f75e9f263680401fbccc777ce60a610a, c7b1bed53bcf4e4ea6484603f46733c7, cdb97e17ab89487eabbfbea0f0847696

#### Prioritized recommendations

1. Add a verified gameplay-state loop: after each dig/build/move, check resource values, error text, and current Core position; stop repeating a target after a confirmed failure and re-localize an adjacent valid block. This directly addresses prolonged fixed-coordinate attempts with iron still 0 and stone 1. (evidence: gga-1:cavebots:872, gga-1:cavebots:1132, gga-1:cavebots:1972, c0fbc6075ccb4e4d859fe2b5a675b6e4)
2. Prioritize reaching and harvesting required resources, then build defenses near the Core before moving it into exposed forest; verify each building actually appears and resource/energy changes before continuing. The run's objective is survival, not exploration, and screenshots show enemies on the forest side while resource totals remain minimal. (evidence: gga-1:cavebots:4, gga-1:cavebots:872, gga-1:cavebots:1680, gga-1:cavebots:1972)
3. Make strategic plans state- and outcome-conditioned: refresh screenshots before spatial actions, use the newest Core coordinates, and avoid long multi-step scripts based on stale observations. Reject or revise contradictory east/west/move-forest plans rather than replaying them. (evidence: c7b1bed53bcf4e4ea6484603f46733c7, 6f3d1537cd554124962e4dfc6f059d3c, ff966c0d07db47fe8caa82dded55279c)
4. Reduce strategic latency and address the 9 script-validation failures so more of the episode can be spent on verified survival actions rather than waiting or rebuilding scripts. (evidence: f75e9f263680401fbccc777ce60a610a, 6f3d1537cd554124962e4dfc6f059d3c)

### off_line

**Status:** complete

#### Gameplay

Score stayed low at 37 (normalized 0.0704); observed scores repeatedly reset or plateaued, with the final screenshot showing the player on the green line but hazards nearby. Trace metrics do not establish which individual controls caused score changes, so action-level effectiveness remains unverified. [health-step-1, health-step-91, health-step-131, health-step-171, health-step-301, health-step-401, stop-final, gga-1:off_line:1988, gga-1:off_line:1992]
Evidence: health-step-1, health-step-91, health-step-131, health-step-171, health-step-301, health-step-401, stop-final, gga-1:off_line:1988, gga-1:off_line:1992

#### Recovery

Initial start and all 12 restarts were confirmed. Start averaged 0.80 s; restart averaged 3.95 s, with one taking 13.44 s. Recovery succeeded operationally, but frequent restarts consumed time and align with repeated score resets; causality is not proven. [de9c37e87d3f412d97a1a822b3a19c9d, f5111c49568f4dcab0ac12695d0d7807, ee255c300c42447c9a9f55e512e2f2f7]
Evidence: de9c37e87d3f412d97a1a822b3a19c9d, f5111c49568f4dcab0ac12695d0d7807, ee255c300c42447c9a9f55e512e2f2f7

#### Execution

193 steps completed with no validation or execution failures; one final strategic action remained pending/unconfirmed. Repeated 200 ms directional chunks and idle actions are present, but no score/health/resource deltas are correlated to executions, so effective versus ineffective action patterns cannot be confidently attributed. [38f8f8af4b5c4cc7b7b5ec6e53d858f6, 2e488f808b2c4e958e2b9857400c1fcb, gameplay_outcome_metrics]
Evidence: 38f8f8af4b5c4cc7b7b5ec6e53d858f6, 2e488f808b2c4e958e2b9857400c1fcb

#### Strategic LLM

16 requests yielded 9 responses (no recorded failures); latency mean 2.13 s, p95 4.27 s. The only supplied strategic finding arrived at 99.2 s, after a 4.6 s response delay, and its proposed up/right navigation action was unconfirmed before run end. Its advice correctly restated line/hazard mechanics and estimated player position, but contribution to score is unverified and too late to help this run. [98208e829c4342a4b3e46b4f4acc0228, gga-1:off_line:1892, 38f8f8af4b5c4cc7b7b5ec6e53d858f6]
Evidence: 98208e829c4342a4b3e46b4f4acc0228, gga-1:off_line:1892, 38f8f8af4b5c4cc7b7b5ec6e53d858f6

#### OCR

No OCR-recognized failure messages, classified failure messages, or current-state records were supplied. Screenshots show score/health-like indicators and hazards, but the trace does not identify failure text; specific failure causes are unknown. [gga-1:off_line:560, gga-1:off_line:872, gga-1:off_line:1988]
Evidence: gga-1:off_line:560, gga-1:off_line:872, gga-1:off_line:1988

#### Memory

The strategic finding retained mechanics (stay on green line, avoid orange, blue heals) and an estimated player position near the vertical line, then recommended existing directional scripts. This is useful but mostly generic; no supplied later outcome demonstrates that memory improved play, and the advice did not prevent the poor score. [98208e829c4342a4b3e46b4f4acc0228, nav_up_left_1, nav_up_right_1]
Evidence: 98208e829c4342a4b3e46b4f4acc0228, nav_up_left_1, nav_up_right_1

#### Prioritized recommendations

1. Prioritize sustained alignment with the green line and avoid hazard exposure; use short, state-checked steering corrections rather than repeated unverified directional chunks. The high score plateaus/resets make survival and time-on-line the key target; validate action outcomes visually because trace deltas are absent. (evidence: health-step-91, health-step-171, health-step-301, health-step-401, gga-1:off_line:1988, gameplay_outcome_metrics)
2. Improve restart handling: detect death promptly, issue Space once, and verify active play before steering. Reduce long recovery delays, especially the 13.44 s restart. (evidence: ee255c300c42447c9a9f55e512e2f2f7, start_restart_metrics)
3. Request strategic guidance earlier and ensure recommendations are executed and checked before episode end; late advice and an unconfirmed final action provided no demonstrated contribution. (evidence: 98208e829c4342a4b3e46b4f4acc0228, 38f8f8af4b5c4cc7b7b5ec6e53d858f6)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome telemetry is effectively absent across all four games: every game reports zero pixel, score, health, and resource changes in measurement coverage, with no assessed executions or correlated recommendation freshness. This prevents reliable action-level credit and encourages blind repetition. [measurement_coverage, gameplay_outcome_metrics, recommendation_freshness_metrics]
- The harness confirms physical inputs but not game progress; treat completed steps as delivery success only. Most steps completed reliably, yet the runs still plateaued or scored poorly. [step_status_counts, gameplay_outcome_metrics]
- Strategic guidance is often delayed or arrives too late for execution, and cross-game state summaries can be stale or inconsistent. The evidence supports freshness and execution checks, not attributing score changes to advice. [strategic_performance_metrics, recommendation_freshness_metrics, strategic_memory]
- OCR/state capture is insufficient for diagnosing failure and recovery: structured failure-message and current-state counts are zero in every game, including runs with repeated restarts or reported errors. [gameplay_failure_metrics, current_state_metrics]

### Game-specific problems

- Asteroid Capitalist: score remained $0 through 59.8 s and reached only $620 (0.108 normalized); confirmed start took 56.3 s. Four proposed scripts were rejected and four strategic requests returned HTTP 502 errors. [health-step-221, stop-final, 8f3f3d1c1da64c5c805b9645c17a880c, script_changes, strategic_llm]
- Blarglike: score stayed at 1 (0 normalized), with no evidenced descent or nutrient gain; battery changes were predominantly negative and one restart did not improve score. Repeated exploration was executed without verified progress. [gga-1:blarglike:1996, objective_indicator_metrics, 66680f9b384749d4a335230227fdd1fe]
- Cavebots: reached only 99/600 (0.165 normalized), with resource totals remaining minimal; repeated fixed-coordinate digging and Core movement were not tied to verified resource gains. Nine proposed scripts failed validation. [stop-final, gga-1:cavebots:872, gga-1:cavebots:1972, script_changes]
- Off Line: finished at 37 (0.0704 normalized) amid plateaus/resets and 12 confirmed restarts. A late strategic action was still unconfirmed at run end. [stop-final, lifecycle_and_recovery, 98208e829c4342a4b3e46b4f4acc0228, 38f8f8af4b5c4cc7b7b5ec6e53d858f6]

### Transferable gameplay knowledge

- Use a short observe–act–verify loop: after a small action, inspect current state and objective indicators before repeating. A physical input confirmation alone is not evidence of movement, collection, damage, or score gain. [step_status_counts, gameplay_outcome_metrics]
- Refresh spatial targets before acting and invalidate a repeated target after verified failure; stale coordinates or direction assumptions recur in Blarglike, Cavebots, and Asteroid Capitalist assessments. [strategic_memory, recommendation_freshness_metrics]
- Game-specific mechanics worth preserving as candidate knowledge, not assumed strategy: Blarglike scoring depends on floor and nutrients and battery is a constraint; Cavebots digging is adjacency-limited, Q/W/E/R build, and RMB moves the Core; Asteroid Capitalist uses mouse aim/left fire with WASD/arrows; Off Line rewards staying on the green line and avoiding hazards. [89a6cdd6de034ec49020ed4108a2af4f, f75e9f263680401fbccc777ce60a610a, strategic_memory, 98208e829c4342a4b3e46b4f4acc0228]

### Script consolidation decisions

- Consolidate duplicate directional and idle primitives into parameterized, short-duration actions; do not retain many near-identical scripts differing only by direction, coordinates, or naming. Use game-specific wrappers for controls and goals. [script_changes]
- Keep compact multi-step scripts only when each step is state-conditioned and can stop/replan after no verified progress. Do not run fixed-coordinate dig, long movement, or exploration batches open-loop. [script_changes, 4fdff585f0c848a789ede03b90b679af, 38f8f8af4b5c4cc7b7b5ec6e53d858f6]
- Repair validation failures before reusing proposals: four rejected in Asteroid Capitalist, four in Blarglike, and nine in Cavebots. Preserve verified control primitives, but require measurable outcome evidence before promoting gameplay macros. [script_changes, step_status_counts]

### Prioritized recommendations

- P1 — Add deterministic per-action before/after state capture and attribution (score, health, resources, position, lifecycle), and expose the deltas to the agent. This is the cross-game blocker to learning which actions work. [measurement_coverage, gameplay_outcome_metrics]
- P2 — Replace long open-loop action sequences with brief state-checked actions and progress gates; stop repeats on unchanged objectives or resource loss. Expected highest score benefit in Blarglike and Cavebots, and enables safer steering in Off Line. [objective_indicator_metrics, gga-1:cavebots:872, health-step-171]
- P3 — Reduce wasted episode time: make Asteroid Capitalist start confirmation prompt; in Off Line verify restart completion and resume quickly; for all games avoid repeated recovery unless a fresh state confirms it is needed. [8f3f3d1c1da64c5c805b9645c17a880c, lifecycle_and_recovery]
- P4 — Improve state freshness and strategic scheduling: reconcile score/resources with deterministic telemetry, refresh targets before spatial actions, and require recommendation execution plus outcome verification. [strategic_memory, recommendation_freshness_metrics, 98208e829c4342a4b3e46b4f4acc0228]
- P5 — Fix script validation and strategic-service reliability, then fall back to known-valid short controls when requests fail or arrive late. These reduce wasted time, but are secondary to establishing verified gameplay progress. [script_changes, strategic_llm, 38f8f8af4b5c4cc7b7b5ec6e53d858f6]

## Deterministic evidence and metrics

## asteroid_capitalist — v3312-20261223_010006-gcastarter_r01_01_asteroid_capitalist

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

- Average findings length: 80.0 words across 5 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3312-20261223_010006-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 70 change(s) across Battery: 6 increased and 64 decreased; maximum values changed in 0 reading(s); 70 change(s) overlap verified script executions. Progress attribution: 0 passive, 66 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 94.5 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3312-20261223_010006-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 9 increased and 1 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 7 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 94.7 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3312-20261223_010006-gcastarter_r01_04_off_line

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

- Average findings length: 92.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 56.33s | N/A | 56.33s | 1 | 0 |
| blarglike | 2.66s | 9.91s | 6.29s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 3.95s | 3.71s | 13 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0606 | 10.5919 | 10.5919 | 10 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.1340 | 60.6764 | 60.6764 | 14 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0648 | 10.5348 | 10.5348 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 6.9018 | 80.2805 | 80.2805 | 14 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
