# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Final raw score was $200 (normalized 0.0347). Score rose slowly, with a loss/reset around 62–66 s and repeated long runs of unchanged or declining score. The evidence supports weak, inconsistent targeting and survivability; it does not establish which specific shots caused kills or losses. Execution outcomes were not formally assessed (0/86), despite trace coverage including score changes for 73/97 eligible executions. No health-change evidence is available.
Evidence: score_progression, benchmark_score, gameplay_outcome_metrics, executions, representative_screenshots

#### Recovery

Start and restart both succeeded: one start averaged 5.83 s and one restart 3.06 s, with 2/2 confirmed. The score reset from $190 at 61.8 s to $0 at 66.2 s, followed by recovery to $200 by the end. The exact reason for the reset is uncertain; treat it as a likely life-loss/restart, not proven causality.
Evidence: start_restart_metrics, score_progression, current_state_metrics

#### Execution

Inputs were usually delivered as requested (95 completed steps, 1 unverified; no execution failures), but 9 proposed scripts were rejected by validation. Early repeated fire at fixed aim and extended movement-only sequences coincided with long periods of no score gain. Later directional fire patterns coincided with gains, but many identical 200 ms actions also had zero or negative score changes; specific effectiveness is uncertain. A notable negative score change (-90) occurred during a confirmed d+fire action, and later fixed d+fire records include -54, -81, -80, and -175; these are correlated score changes, not proof the inputs caused losses. Strategic scripts sometimes requested 2–3 s holds but physically progressed in short chunks; e.g. fly_up_fire requested 3 s and was completed as 600 ms total in sampled trace.
Evidence: script_execution, input_activity, executions, gameplay_outcome_metrics, script_changes

#### Strategic LLM

Recommendations were mixed and often stale: median source-to-execution delay was 9.33 s; one spatial recommendation was stale and four uncertain. One recommendation identified the mismatch between the then-current below-player aim and upper-right enemies, but subsequent guidance generalized into broad directional fire scripts. Strategic response latency was substantial (mean 6.76 s, p95 9.61 s); 12 requests yielded 10 responses, 1 unanswered, and no recorded failed/invalid responses. Contribution is inconclusive: strategic fire was followed by a $20 increase in one correlated execution, but other recommendations had zero or unavailable outcome attribution.
Evidence: strategic_performance_metrics, recommendation_freshness_metrics, strategic_requests, executions, strategic_memory

#### OCR

OCR recognized many UI and gameplay fragments, including the initial Play/control instructions and score text, but outputs were noisy (many symbols or garbled values). The final screen OCR includes '$200'; representative screenshot evidence shows the score and enemy formations. No failure message was detected or recorded, so failure messaging cannot be assessed beyond that absence.
Evidence: representative_ocr_messages, gameplay_failure_metrics, current_state_metrics, representative_screenshots

#### Memory

The retained strategic memory usefully captured controls, score objective, rough player/enemy positions, and earlier action history. However, it repeatedly carried forward stale position/score statements and unverified claims that previous fire had produced zero score change; the context was not consistently reconciled with current state. Retention quality is therefore mixed, and impact on final score is uncertain.
Evidence: strategic_memory, strategic_requests, representative_screenshots, score_progression

#### Prioritized recommendations

1. Close the outcome-feedback loop: assess each action against pre/post score and fresh screenshots, then stop or change aim/movement patterns after repeated zero or negative score deltas. Prioritize this because many executions were unassessed and fixed patterns had mixed score associations. (evidence: gameplay_outcome_metrics, executions, input_activity)
2. Use fresh, short-horizon targeting: re-detect the player and enemy positions before aiming, prefer enemy-aligned fire, and avoid reusing spatial recommendations after roughly 9 s of latency. (evidence: recommendation_freshness_metrics, strategic_memory, representative_screenshots)
3. Improve survivability and reset handling: monitor the life indicators and respond promptly when the score/lifecycle resets; use movement only when it supports evasion or positioning rather than long movement-only bursts. The exact cause of the observed reset remains uncertain. (evidence: score_progression, start_restart_metrics, representative_screenshots, input_activity)
4. Reduce strategic response delay and validate generated scripts before selection; reject overly long holds when the controller executes in short chunks, and repair the 9 script validation failures. (evidence: strategic_performance_metrics, recommendation_freshness_metrics, script_execution, script_changes)

### blarglike

**Status:** unavailable

Unavailable: ValueError: invalid structured response: ['gga-1:blarglike:232', 'gga-1:blarglike:1996', 'gga-1:blarglike:1996'] has non-unique elements

### cavebots

**Status:** complete

#### Gameplay

Score was 97 s (0.162 normalized) before defeat; no mutant-base win. Gameplay stayed focused on digging/moving near the Core, with no confirmed resource collection or defense build. The trace supports failed/ineffective-looking attempts, but outcome metrics assess 0/91 eligible actions, so individual action effectiveness is largely uncertain. Energy rose from about 20 to 27; that alone does not establish which actions caused the gains.
Evidence: gga-1:cavebots:1984, health-step-331, gga-1:cavebots:4, gga-1:cavebots:1968, 0e27ba68def44c308d88f6d12cdc7803, 6e1671fdca404f6d802f868e3fa008d9, gameplay_outcome_metrics

#### Recovery

No start or restart was recorded (start_count=0, restart_count=0); the trace instead ends in defeat at 99.2 s. Thus restart effectiveness cannot be assessed. The attempted PLAY clicks cannot be distinguished from other clicks by the supplied start/restart metrics.
Evidence: start_restart_metrics, gga-1:cavebots:1968, gga-1:cavebots:1984

#### Execution

Physical input execution was mostly reliable: 94 completed steps, none failed or mismatched, with one pending/unconfirmed step at the end. However, 13 scripts were rejected during validation, including many dig variants and move_core_right. Repeated identical left-click patterns (20 actions early and 54 later) and repeated ArrowDown scrolling were not followed by outcome assessment; their usefulness is uncertain. The long late run of repeated clicks and the repeated dig attempts did not yield a verified defense build or resource increase in the supplied evidence.
Evidence: script_execution.step_status_counts, script_execution.validation_failure_count, script_execution.rejected_script_ids, input_activity.repeated_action_candidates_requiring_visual_result_check, 9e34c88efc6e44dfbf138306371d5170, gameplay_outcome_metrics

#### Strategic LLM

The LLM produced 11 findings from 12 requests, with about 7.9 s mean latency (p95 9.4 s); one request was unanswered. Its high-level priorities—expand tunnels, gather resources, build generators/turrets/factories—fit the objective, but recommendations were often spatially uncertain or stale (12 uncertain, 3 stale) and arrived about 9.5 s after source observations on average. Repeated stale coordinates, failed-dig context and lack of verified building make contribution to score unclear; the only strategic build attempt was a turret, with no evidence confirming a build.
Evidence: strategic_llm, recommendation_freshness_metrics, ae65466c1d4945aea609d7ff341ebe4b, 4ca3789aa8294f689c773714c3579d7e, gga-1:cavebots:832

#### OCR

OCR captured useful contextual hints and errors, including “Unreachable block,” “Error: can't dig here,” “Outer block (indestructible),” “Harvesters collect it,” and the terminal “Defeat!”. Yet the pipeline classified 0 of 1,649 recognized text regions strategically, leaving all awaiting assessment; many resource/HP readings were also noisy or incomplete. The explicit boundary and dig errors should have stopped repeated guesses at blocked or invalid targets.
Evidence: gga-1:cavebots:96, gga-1:cavebots:648, gga-1:cavebots:956, gga-1:cavebots:1920, gga-1:cavebots:1968, gameplay_failure_metrics

#### Memory

Retained memory usefully recorded controls, prior dig failures, the indestructible boundary, resource scarcity, and a defense-oriented objective. But it repeatedly reused stale Core coordinates and contradictory directional assumptions, and the execution histories supplied to later requests included pending/unconfirmed records. Memory therefore preserved context but did not reliably convert feedback into a validated, current plan; whether it improved play is uncertain.
Evidence: strategic_memory, 4dcface66a8947a4a7df8255378d3a76, 243d92957b02454db5d3a06d9b4e4257, db1581d50a3d4567ad1bd199f8f5e9a4, recommendation_freshness_metrics

#### Prioritized recommendations

1. Make action selection feedback-driven: after each dig/build/move, inspect current tooltip and state, update the Core location, and stop/replan immediately on “can't dig,” “unreachable,” or indestructible-block hints. Do not repeat fixed coordinates without fresh confirmation. (evidence: gga-1:cavebots:96, gga-1:cavebots:956, gga-1:cavebots:1288, recommendation_freshness_metrics, input_activity.repeated_action_candidates_requiring_visual_result_check)
2. Use a short, validated opening plan that secures resources and builds a generator, then defensive turrets/factories on confirmed legal spots; verify each build via resource/UI change before proceeding. The run ended with Energy 27 and no verified resource stock or defense. (evidence: gga-1:cavebots:1984, gga-1:cavebots:648, gga-1:cavebots:816, 4ca3789aa8294f689c773714c3579d7e, script_changes)
3. Reduce strategic-response staleness: shorten the decision loop or prioritize fresh observations before executing spatial scripts. Current source-to-execution delay is about 9.5 s median, with 3 stale recommendations. (evidence: recommendation_freshness_metrics, strategic_llm)
4. Improve assessment instrumentation so post-action outcomes (especially building, resource, Core HP, defeat/restart) are explicitly attributed; current metrics assess 0/91 eligible executions, preventing confident identification of effective actions. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, current_state_metrics, start_restart_metrics)

### off_line

**Status:** complete

#### Gameplay

Low score: final raw score 19 / normalized 0.064, despite a peak of 50. Score repeatedly resets after death; the player often gets back to the line and rebuilds, but dies 12 times. The board shows a central green line with moving orange hazards and blue heals; exact collision causes are not established. Action outcomes are unassessed (0/126), so no individual input can be called proven effective or ineffective.
Evidence: gga-1:off_line:1996, health-step-371, health-step-431, gga-1:off_line:720, gga-1:off_line:1692, gga-1:off_line:1992

#### Recovery

Start succeeded quickly (0.82 s). All 12 restarts were confirmed, averaging 3.64 s, but some took 7.23–8.01 s; deaths/reset episodes are visible in score drops (43→6, 33→8, 18→1, 50→7). Recovery is reliable but costly, and repeated restart attempts do not prevent subsequent deaths.
Evidence: e6de0a2b569942c19174f3cd5d4516f7, e293cb2ecc90420b9eb1fde4fbc6716a, 159cbaac0b40406b8d44c28288f013b8, health-step-156, health-step-271, health-step-331, health-step-381

#### Execution

Input delivery was mostly sound: 196 steps completed, with no validation or execution failures; one step remained pending and 463 inputs were confirmed overall. Patterns include repeated 200 ms cardinal and diagonal holds and some idle periods. Up holds coincided with score recovery in several windows (e.g. 3→9, 7→43, 4→19), while repeated right/up and down/left groups also occurred during play; trace metrics do not link per-action outcomes, so effectiveness/ineffectiveness remains uncertain. Idles at 79.9–82.5 s preceded a rise from 18 to 50, but correlation does not establish causality.
Evidence: gga-1:off_line:1996, gga-1:off_line:1992, 3dbfd5be05f949318a6d096de0ce56ad, 70be9030d5454ca0ad709151431b2760, 4e5c8cd8dcb94bf59d3dc56c056d6a0a, gameplay_outcome_metrics

#### Strategic LLM

Fourteen requests produced seven responses, with no recorded failures, timeouts, or invalid responses. No strategic findings, recommendations, or request-to-execution correlations are supplied, so recommendation quality and contribution cannot be assessed; the high score windows cannot be attributed to strategic advice.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

OCR repeatedly captured the key instructions: stay on the green line, avoid orange squares, collect blue squares for health, steer with arrow keys, and score is time on the line. It also captured the restart prompt, supporting restart detection. OCR recognized many regions, but none were strategically classified; there are no detected failure-message records. This indicates no failure text was recorded, not that no deaths occurred.
Evidence: gga-1:off_line:4, gga-1:off_line:1412, gameplay_failure_metrics, current_state_metrics

#### Memory

No strategic memory entries are supplied (strategic_memory is empty), and no retained policy or learned action-to-outcome pattern can be verified. Thus useful/retained memory contribution is unknown; the run did repeatedly observe the game instructions, but that is not evidence they were retained as memory.
Evidence: strategic_memory, gga-1:off_line:4, gameplay_outcome_metrics

#### Prioritized recommendations

1. Improve closed-loop line tracking: localize the player and green line, steer with short corrective pulses, and verify position before extending holds. The run repeatedly loses score and spends much of its time rebuilding; precise action effects remain unverified. (evidence: benchmark_score, health-step-156, health-step-271, health-step-331, health-step-381, gameplay_outcome_metrics)
2. Add explicit observation-based health/death and restart-state handling. Restart only when the game is visibly over, confirm the new active state, and avoid long recovery stalls; restart durations reached about 8 s. (evidence: start_restart_metrics, e293cb2ecc90420b9eb1fde4fbc6716a, 159cbaac0b40406b8d44c28288f013b8, gga-1:off_line:1412, gga-1:off_line:1692)
3. Instrument per-action score/position outcomes and correlate them with before/after frames, then retain validated action patterns. Current outcome assessment is 0/126 and score/health change coverage is zero, preventing reliable selection of effective steering. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, recommendation_freshness_metrics)
4. Use the instructions as an explicit priority rule: remain on green, avoid orange, and collect blue healing squares when reachable without leaving the line. Do not assume the observed score recovery proves any particular key pattern works. (evidence: gga-1:off_line:4, gga-1:off_line:720, gga-1:off_line:1692)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome attribution is the highest-impact shared measurement gap: per-action assessment is 0 for Asteroid Capitalist, CaveBots, and Off_Line, despite trace coverage showing score changes in Asteroid and frequent screenshots in Off_Line. Do not use pixel changes alone to infer action effectiveness. [gameplay_outcome_metrics; measurement_coverage]
- OCR text was captured but not strategically classified across games (0 classified; thousands awaiting assessment), so actionable instructions, errors, and state cues were not fed into decisions. CaveBots’ explicit dig errors and Off_Line’s instructions are notable missed inputs. [gameplay_failure_metrics]
- Strategic loops were slow relative to changing scenes: source-to-execution medians were roughly 9–10 seconds in Asteroid, Blarglike, and CaveBots, with stale/uncertain spatial guidance; this undermines reuse of fixed positions. [recommendation_freshness_metrics]
- Trace accounting sometimes left a terminal action pending/unverified, while physical execution was otherwise mostly reliable; distinguish confirmed delivery from verified gameplay effect. [latest_state; script_execution.step_status_counts]

### Game-specific problems

- Asteroid Capitalist: normalized score 0.0347; early score stagnation, a reset/drop near 62–66 s, and mixed gains/losses during fixed directional fire. Nine proposed scripts failed validation; long requested holds did not always execute as one continuous hold. [benchmark_score; score_progression; script_execution; script_changes]
- Blarglike: raw score stayed at 1 (normalized 0); battery remained 46/50, and the trace does not establish progression beyond Floor 1. The assessment is unavailable due to a duplicate-evidence-ID validation error, so gameplay-specific causal judgments should be withheld. Four movement scripts were rejected; late repeated recommendations reused old observations. [benchmark_score; latest_state; script_execution; recommendation_freshness; game_assessments.blarglike.error]
- CaveBots: normalized score 0.162, ending in defeat without a verified win, resource stock increase, or defense build. Repeated digging/movement near the Core and 13 rejected scripts indicate experimentation without a validated resource-to-defense sequence; OCR recorded blocked/unreachable dig feedback. [benchmark_score; current_state_metrics; script_changes; representative_ocr_messages]
- Off_Line: normalized score 0.064, peak raw score 50, and 12 restarts; frequent resets erase progress. Controls and objective were stated clearly by OCR, but no correlated recommendations or action-outcome assessments were available. [benchmark_score; lifecycle_and_recovery; representative_ocr_messages; recommendation_freshness_metrics]

### Transferable gameplay knowledge

- Separate reliable input delivery from gameplay success: most physical steps completed, but evidence does not support attributing score changes to particular actions. [script_execution.step_status_counts; gameplay_outcome_metrics]
- Use short action-observation cycles for spatial or changing-state tasks; delayed recommendations should be re-grounded in a fresh frame before execution. [recommendation_freshness_metrics]
- Treat OCR as a decision signal, not merely a transcript: explicit controls/objectives and error messages should update the policy and terminate invalid repeated actions. [representative_ocr_messages; gameplay_failure_metrics]
- Prefer validated primitives and verify their effect before composing long scripts; reject counts and repeated actions point to wasted exploration, not proof that any one action caused a poor score. [script_execution; script_changes]

### Script consolidation decisions

- Asteroid Capitalist: consolidate the many aim/fire variants into a small parameterized fire-and-move primitive; retain only validated variants and remove unselected fixed-coordinate variants. Repair the 9 validation failures before strategy tuning. [script_changes; script_execution]
- Blarglike: keep cardinal movement primitives; remove duplicate explore variants unless testing shows longer holds improve traversal. Fix validation so the four rejected movement scripts are usable. [script_changes; script_execution]
- CaveBots: replace coordinate-named dig variants with a compact, state-grounded dig/build interface that takes a freshly confirmed target; keep a few validated actions for exploration, resource gathering, and construction. [script_changes; recommendation_freshness_metrics]
- Off_Line: no script changes were proposed; retain the small cardinal/diagonal input set and parameterize pulse duration instead of proliferating near-duplicate scripts. [script_changes; script_execution]

### Prioritized recommendations

- P1 — Add reliable post-action outcome attribution across all games: capture pre/post score, health/resources, lifecycle, and frame; mark effect unknown when signals are absent. This is prerequisite to learning which actions improve score. [gameplay_outcome_metrics; measurement_coverage]
- P2 — Make strategy closed-loop and freshness-gated: execute short pulses, observe, compare state, and replan; discard stale spatial recommendations rather than replaying them. [recommendation_freshness_metrics; script_execution]
- P3 — Promote OCR cues into policy triggers: stop blocked CaveBots digs, follow Off_Line’s green-line/avoid-orange/heal guidance, and use Blarglike state indicators to detect progress or stagnation. [representative_ocr_messages; gameplay_failure_metrics]
- P4 — Prioritize game-specific score recovery: Off_Line needs line tracking and fewer deaths; CaveBots needs a validated resource-then-defense route; Asteroid needs target-aligned fire with survivability checks; Blarglike needs a verified path beyond its stalled score-1 state. [benchmark_score; lifecycle_and_recovery; script_changes]
- P5 — Consolidate and validate scripts before runs, and fix evidence-ID uniqueness so complete per-game assessments can be generated; avoid spending runtime on rejected variants or unusable reports. [script_execution; script_changes; game_assessments.blarglike.error]

## Deterministic evidence and metrics

## asteroid_capitalist — v3321-20261223_040647-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2664; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2664.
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

- Average findings length: 75.2 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3321-20261223_040647-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `unavailable`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 74 change(s) across Battery, Nutrients: 6 increased and 67 decreased; maximum values changed in 0 reading(s); 74 change(s) overlap verified script executions. Progress attribution: 0 passive, 66 action-associated, and 8 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2356; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2356.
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

- Average findings length: 87.8 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3321-20261223_040647-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 9 increased and 1 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 3 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1649; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1649.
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

- Average findings length: 99.1 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3321-20261223_040647-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1953; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1953.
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
| asteroid_capitalist | 5.83s | 3.06s | 4.44s | 2 | 0 |
| blarglike | 1.42s | 8.80s | 6.34s | 3 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.82s | 3.64s | 3.42s | 13 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 208 | 160 | 0 | 0 | 0 |
| blarglike | 211 | 127 | 250 | 0 | 0 |
| cavebots | 189 | 0 | 165 | 0 | 0 |
| off_line | 394 | 1 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/86 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/90 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/91 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/126 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 94/97 (96.9%) | 86/97 (88.7%) | 73/97 (75.3%) | 0/97 (0.0%) | 0/97 (0.0%) | 46/97 (47.4%) |
| blarglike | 102/103 (99.0%) | 90/103 (87.4%) | 63/103 (61.2%) | 0/103 (0.0%) | 84/103 (81.6%) | 38/103 (36.9%) |
| cavebots | 94/95 (98.9%) | 91/95 (95.8%) | 0/95 (0.0%) | 82/95 (86.3%) | 0/95 (0.0%) | 49/95 (51.6%) |
| off_line | 191/197 (97.0%) | 126/197 (64.0%) | 0/197 (0.0%) | 0/197 (0.0%) | 0/197 (0.0%) | 188/197 (95.4%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 86 | 0 | 0 | 0 | 0 | 0 | 0/86 |
| blarglike | 90 | 0 | 0 | 0 | 0 | 0 | 0/90 |
| cavebots | 91 | 0 | 0 | 0 | 0 | 0 | 0/91 |
| off_line | 126 | 0 | 0 | 0 | 0 | 0 | 0/126 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 6 | 6.48s / 8.47s | 2.25s / 3.56s | 9.33s / 10.15s | N/A |
| blarglike | 23 | 7.71s / 9.19s | 4.16s / 9.20s | 10.30s / 17.88s | N/A |
| cavebots | 15 | 8.66s / 9.57s | 0.83s / 2.14s | 9.55s / 10.50s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 1 | 4 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 3 | 12 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0276 | 0.0349 | 0.0349 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0031 | 0.0038 | 0.0038 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0316 | 0.0394 | 0.0394 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0014 | 208 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.1825 | 0.4490 | 0.7807 | 208 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0014 | 0.1880 | 0.1880 | 12 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 208 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0019 | 0.0139 | 208 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0356 | 10.2164 | 10.2164 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.4625 | 9.6161 | 9.6161 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.4905 | 9.6487 | 9.6487 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 132.0510 | 177.0658 | 254.5351 | 400 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 102.0772 | 164.6232 | 254.5351 | 208 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 147.1314 | 178.6987 | 197.6915 | 192 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 9 | 9 |
| asteroid_capitalist | Delayed `af16d36c133c4d50b8f5631edae87f29`: 10.216s vs 10.000s | N/A | N/A | P01=0.0248, P02=0.0028, P03=0.0280, P04=0.0003, P05=0.0000, P06=0.2702, P07=0.1880, P08=1.0000, P08_processing_duration=0.0001, P09=10.2164, P10=7.4625, P11=7.4905, P12=129.3307, P12_agent_process=100.8475, P12_ppocr_worker_process=129.3307 | 1 |
| asteroid_capitalist | Delayed `6e18e5030f704bf7a90cdac90ab0081b`: 10.201s vs 10.000s | N/A | N/A | P01=0.0256, P02=0.0034, P03=0.0299, P04=0.0005, P05=0.0000, P06=0.3304, P07=0.1639, P08=3.0000, P08_processing_duration=0.0005, P09=10.2010, P10=6.2233, P11=6.2532, P12=167.8836, P12_agent_process=119.7417, P12_ppocr_worker_process=167.8836 | 1 |
| asteroid_capitalist | Delayed `d918ee9d098740009271965331227832`: 10.055s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0038, P03=0.0394, P04=0.0004, P06=0.2286, P07=0.0154, P08=4.0000, P08_processing_duration=0.0007, P09=10.0555, P12=144.9178, P12_agent_process=129.9122, P12_ppocr_worker_process=144.9178 | 1 |
| asteroid_capitalist | Delayed `b3afb57287c04f18bd6ffed3ccd44b4a`: 10.045s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0037, P03=0.0327, P04=0.0002, P05=0.0000, P06=0.1426, P07=0.0112, P08=1.0000, P08_processing_duration=0.0005, P09=10.0447, P10=5.8166, P11=5.8494, P12=166.0629, P12_agent_process=101.1577, P12_ppocr_worker_process=166.0629 | 1 |
| asteroid_capitalist | Delayed `51096afb48b44eaa8d2c3450664110ef`: 10.037s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0035, P03=0.0343, P04=0.0003, P05=0.0000, P06=0.1532, P07=0.0013, P08=3.0000, P08_processing_duration=0.0006, P09=10.0370, P10=7.6652, P11=7.6995, P12=151.6409, P12_agent_process=98.3570, P12_ppocr_worker_process=151.6409 | 1 |
| asteroid_capitalist | Delayed `297407d9bf43415c84c1246510d1c43f`: 10.036s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0023, P03=0.0294, P04=0.0002, P05=0.0000, P06=0.0947, P07=0.0423, P08=1.0000, P08_processing_duration=0.0003, P09=10.0356, P10=6.1597, P11=6.1891, P12=157.2710, P12_agent_process=143.6500, P12_ppocr_worker_process=157.2710 | 1 |
| asteroid_capitalist | Delayed `4de891dd50574bd7b59e3f5b5b0e0b86`: 10.034s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0031, P03=0.0326, P04=0.0003, P05=0.0000, P06=0.2360, P07=0.0006, P08=2.0000, P08_processing_duration=0.0003, P09=10.0336, P10=9.6161, P11=9.6487, P12=136.3177, P12_agent_process=101.3084, P12_ppocr_worker_process=136.3177 | 1 |
| asteroid_capitalist | Delayed `524a514bc1fa4769a0eec52e66bf82a6`: 10.032s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0030, P03=0.0305, P04=0.0003, P05=0.0000, P06=0.1031, P07=0.0007, P08=2.0000, P08_processing_duration=0.0007, P09=10.0320, P10=8.0839, P11=8.1144, P12=145.0372, P12_agent_process=224.7729, P12_ppocr_worker_process=145.0372 | 1 |
| asteroid_capitalist | Delayed `d967298322f144b1b7be12113a6215e3`: 10.031s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0038, P03=0.0293, P04=0.0002, P05=0.0000, P06=0.1998, P07=0.0009, P08=2.0000, P08_processing_duration=0.0002, P09=10.0313, P10=8.9278, P11=8.9571, P12=197.6915, P12_agent_process=101.7537, P12_ppocr_worker_process=197.6915 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0324 | 0.0358 | 0.0358 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0027 | 0.0101 | 0.0101 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0355 | 0.0498 | 0.0498 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0028 | 211 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 15 |
| blarglike | Gameplay callback duration (P06) | 0.2634 | 0.8342 | 0.9370 | 211 |
| blarglike | Event loop scheduling delay (P07) | 0.0014 | 0.5078 | 0.5078 | 16 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 3.0000 | 4.0000 | 211 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0023 | 0.0044 | 211 |
| blarglike | Strategic request interval (P09) | 10.0386 | 10.5433 | 10.5433 | 15 |
| blarglike | Strategic inference duration (P10) | 6.8850 | 8.3036 | 8.3036 | 16 |
| blarglike | Total strategic request duration (P11) | 6.9199 | 8.3388 | 8.3388 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 139.7526 | 190.1077 | 287.3976 | 407 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.5092 | 161.1318 | 204.0833 | 211 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 164.7341 | 198.2558 | 287.3976 | 196 |
| blarglike | Delayed strategic requests | N/A | N/A | 12 | 12 |
| blarglike | Delayed `c7ec787aa1484ad1a7ce0d926c055da2`: 10.543s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0028, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.5062, P07=0.5078, P08=2.0000, P08_processing_duration=0.0018, P09=10.5433, P10=7.8636, P11=7.8988, P12=179.8569, P12_agent_process=163.5874, P12_ppocr_worker_process=179.8569 | 1 |
| blarglike | Delayed `ee447a3acf99499984d9687ccaf4cec8`: 10.463s vs 10.000s | N/A | N/A | P01=0.0358, P02=0.0035, P03=0.0397, P04=0.0002, P05=0.0000, P06=0.4827, P07=0.4226, P08=3.0000, P08_processing_duration=0.0012, P09=10.4629, P10=6.9786, P11=7.0183, P12=172.2370, P12_agent_process=100.3185, P12_ppocr_worker_process=172.2370 | 1 |
| blarglike | Delayed `d2641ab0682f4918a77be6015c85a4b5`: 10.462s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0037, P03=0.0363, P04=0.0002, P05=0.0000, P06=0.4975, P07=0.4248, P08=3.0000, P08_processing_duration=0.0013, P09=10.4616, P10=7.5692, P11=7.6055, P12=185.4838, P12_agent_process=163.8132, P12_ppocr_worker_process=185.4838 | 1 |
| blarglike | Delayed `33033b23f28642f1ae95f3f4919b625c`: 10.454s vs 10.000s | N/A | N/A | P01=0.0330, P02=0.0022, P03=0.0355, P04=0.0002, P05=0.0000, P06=0.4897, P07=0.4183, P08=2.0000, P08_processing_duration=0.0017, P09=10.4541, P10=7.3236, P11=7.3591, P12=287.3976, P12_agent_process=100.3553, P12_ppocr_worker_process=287.3976 | 1 |
| blarglike | Delayed `b6281e0f204e465f8f83fac92492613c`: 10.446s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0015, P03=0.0355, P04=0.0002, P05=0.0000, P06=0.4992, P07=0.4527, P08=2.0000, P08_processing_duration=0.0002, P09=10.4461, P10=6.4233, P11=6.4587, P12=201.8644, P12_agent_process=100.8903, P12_ppocr_worker_process=201.8644 | 1 |
| blarglike | Delayed `fecbc972659b46de88592600167f1a7b`: 10.436s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0030, P03=0.0360, P04=0.0003, P05=0.0000, P06=0.4899, P07=0.3997, P08=3.0000, P08_processing_duration=0.0013, P09=10.4363, P10=6.0614, P11=6.0973, P12=206.4480, P12_agent_process=100.2721, P12_ppocr_worker_process=206.4480 | 1 |
| blarglike | Delayed `5e37fd2e816a428baab7a3a4ab878779`: 10.043s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0101, P03=0.0409, P04=0.0005, P06=0.5085, P07=0.0017, P08=3.0000, P08_processing_duration=0.0014, P09=10.0432, P10=6.0069, P11=6.0477, P12=172.3868, P12_agent_process=109.9937, P12_ppocr_worker_process=172.3868 | 1 |
| blarglike | Delayed `6bd47c942fed401d8ce0e290f4975deb`: 10.039s vs 10.000s | N/A | N/A | P01=0.0338, P02=0.0029, P03=0.0369, P04=0.0006, P05=0.0000, P06=0.3412, P07=0.0010, P08=3.0000, P08_processing_duration=0.0006, P09=10.0386, P10=7.8203, P11=7.8572, P12=185.5583, P12_agent_process=100.5759, P12_ppocr_worker_process=185.5583 | 1 |
| blarglike | Delayed `009b6ad627af40f78eb46e31ad695e37`: 10.038s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0026, P03=0.0352, P04=0.0003, P05=0.0000, P06=0.4841, P07=0.0023, P08=3.0000, P08_processing_duration=0.0011, P09=10.0380, P10=8.3036, P11=8.3388, P12=149.5607, P12_agent_process=101.3238, P12_ppocr_worker_process=149.5607 | 1 |
| blarglike | Delayed `292be83d21704d53b5ec3b193280fc99`: 10.036s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0037, P03=0.0341, P04=0.0004, P05=0.0000, P06=0.4738, P07=0.0012, P08=3.0000, P08_processing_duration=0.0011, P09=10.0362, P10=7.2674, P11=7.3015, P12=175.5471, P12_agent_process=155.6319, P12_ppocr_worker_process=175.5471 | 1 |
| blarglike | Delayed `ef7e9a3de4b546a2b8ad2495e04e53ca`: 10.035s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0027, P03=0.0340, P04=0.0003, P05=0.0000, P06=0.1429, P07=0.0007, P08=3.0000, P08_processing_duration=0.0001, P09=10.0352, P10=7.7563, P11=7.7903, P12=189.8502, P12_agent_process=101.3185, P12_ppocr_worker_process=189.8502 | 1 |
| blarglike | Delayed `6a001c98e81f4e4e8940072f0d2ac977`: 10.016s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0023, P03=0.0498, P04=0.0006, P05=0.0000, P06=0.0343, P07=0.0009, P08=2.0000, P08_processing_duration=0.0010, P09=10.0158, P10=2.6583, P11=2.7081, P12=173.9045, P12_agent_process=115.7726, P12_ppocr_worker_process=173.9045 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0297 | 0.0360 | 0.0360 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0049 | 0.0091 | 0.0091 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0351 | 0.0432 | 0.0432 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0008 | 0.0018 | 0.0042 | 189 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0002 | 0.0002 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1559 | 0.8231 | 0.9655 | 189 |
| cavebots | Event loop scheduling delay (P07) | 0.0387 | 0.2459 | 0.2459 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 189 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0018 | 0.0052 | 189 |
| cavebots | Strategic request interval (P09) | 10.0847 | 10.2801 | 10.2801 | 11 |
| cavebots | Strategic inference duration (P10) | 7.8076 | 9.8616 | 9.8616 | 11 |
| cavebots | Total strategic request duration (P11) | 7.8418 | 9.8961 | 9.8961 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 141.8965 | 179.1345 | 202.0313 | 356 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.1349 | 198.1844 | 202.0313 | 189 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 152.4161 | 170.3748 | 194.2182 | 167 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `db1581d50a3d4567ad1bd199f8f5e9a4`: 10.280s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0055, P03=0.0337, P04=0.0006, P05=0.0000, P06=0.5153, P07=0.2459, P08=3.0000, P08_processing_duration=0.0010, P09=10.2801, P10=7.0245, P11=7.0581, P12=150.4233, P12_agent_process=103.7608, P12_ppocr_worker_process=150.4233 | 1 |
| cavebots | Delayed `23cb0dfee10943599a5812fddd6e9d2f`: 10.229s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0040, P03=0.0342, P04=0.0003, P05=0.0000, P06=0.4966, P07=0.1947, P08=2.0000, P08_processing_duration=0.0003, P09=10.2295, P10=7.8076, P11=7.8418, P12=146.5258, P12_agent_process=104.2158, P12_ppocr_worker_process=146.5258 | 1 |
| cavebots | Delayed `18f9143ddd21480cadc6fce32021a2e7`: 10.137s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0049, P03=0.0356, P04=0.0003, P06=0.5683, P07=0.1010, P08=2.0000, P08_processing_duration=0.0004, P09=10.1372, P12=165.4141, P12_agent_process=103.3359, P12_ppocr_worker_process=165.4141 | 1 |
| cavebots | Delayed `4dcface66a8947a4a7df8255378d3a76`: 10.124s vs 10.000s | N/A | N/A | P01=0.0360, P02=0.0064, P03=0.0432, P04=0.0003, P05=0.0000, P06=0.4756, P07=0.0798, P08=2.0000, P08_processing_duration=0.0012, P09=10.1241, P10=7.6643, P11=7.7075, P12=152.4306, P12_agent_process=103.2805, P12_ppocr_worker_process=152.4306 | 1 |
| cavebots | Delayed `1c067bd38977466c8722f2504304fdab`: 10.089s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0046, P03=0.0382, P04=0.0014, P05=0.0002, P06=0.5256, P07=0.0499, P08=3.0000, P08_processing_duration=0.0002, P09=10.0890, P10=8.2658, P11=8.3040, P12=161.0369, P12_agent_process=110.8675, P12_ppocr_worker_process=161.0369 | 1 |
| cavebots | Delayed `ae65466c1d4945aea609d7ff341ebe4b`: 10.085s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0030, P03=0.0331, P04=0.0003, P05=0.0000, P06=0.1209, P07=0.0509, P08=1.0000, P08_processing_duration=0.0009, P09=10.0847, P10=7.9399, P11=7.9730, P12=164.2095, P12_agent_process=102.5061, P12_ppocr_worker_process=164.2095 | 1 |
| cavebots | Delayed `9640d50c2c914abb891d7cc58d6f79b4`: 10.067s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0091, P03=0.0384, P04=0.0003, P05=0.0000, P06=0.2917, P07=0.0276, P08=1.0000, P08_processing_duration=0.0007, P09=10.0668, P10=7.4491, P11=7.4876, P12=169.0026, P12_agent_process=100.5977, P12_ppocr_worker_process=169.0026 | 1 |
| cavebots | Delayed `243d92957b02454db5d3a06d9b4e4257`: 10.037s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0048, P03=0.0360, P04=0.0003, P05=0.0000, P06=0.4827, P07=0.0002, P08=2.0000, P08_processing_duration=0.0003, P09=10.0367, P10=7.3387, P11=7.3746, P12=167.9592, P12_agent_process=176.6676, P12_ppocr_worker_process=167.9592 | 1 |
| cavebots | Delayed `ecf271d15a1041e8bb0a414f1d76dec4`: 10.036s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0059, P03=0.0345, P04=0.0005, P05=0.0000, P06=0.1180, P07=0.0014, P08=2.0000, P08_processing_duration=0.0011, P09=10.0364, P10=9.8616, P11=9.8961, P12=145.5281, P12_agent_process=100.8901, P12_ppocr_worker_process=145.5281 | 1 |
| cavebots | Delayed `f297fee667ca4306954023e570c40893`: 10.036s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0045, P03=0.0347, P04=0.0013, P05=0.0000, P06=0.1505, P07=0.0008, P08=2.0000, P08_processing_duration=0.0005, P09=10.0361, P10=7.8852, P11=7.9199, P12=194.2182, P12_agent_process=142.0560, P12_ppocr_worker_process=194.2182 | 1 |
| cavebots | Delayed `097505643d4d407086ce9816635ac36a`: 10.034s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0030, P03=0.0319, P04=0.0002, P05=0.0000, P06=0.4798, P07=0.0010, P08=3.0000, P08_processing_duration=0.0011, P09=10.0337, P10=7.5457, P11=7.5776, P12=155.7797, P12_agent_process=103.1740, P12_ppocr_worker_process=155.7797 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0006 | 0.0006 | 14 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0017 | 0.0017 | 14 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0022 | 0.0022 | 14 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0007 | 394 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 7 |
| off_line | Gameplay callback duration (P06) | 0.0947 | 0.1772 | 0.4818 | 394 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0018 | 0.0018 | 14 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 394 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0007 | 0.0032 | 394 |
| off_line | Strategic request interval (P09) | 7.1962 | 10.0056 | 10.0056 | 13 |
| off_line | Strategic inference duration (P10) | 2.0616 | 4.3015 | 4.3015 | 14 |
| off_line | Total strategic request duration (P11) | 2.0627 | 4.3038 | 4.3038 | 14 |
| off_line | Agent/OCR worker CPU utilization (P12) | 128.9582 | 213.6290 | 272.6117 | 770 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.4701 | 136.4728 | 179.2398 | 394 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 169.4903 | 225.1808 | 272.6117 | 376 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `b97b0e5a98ad45f4bda3b7557b0dee90`: 10.006s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0002, P03=0.0008, P04=0.0000, P06=0.0661, P07=0.0000, P08=2.0000, P08_processing_duration=0.0002, P09=10.0056, P10=2.0395, P11=2.0404, P12=128.9258, P12_agent_process=101.4474, P12_ppocr_worker_process=128.9258 | 1 |
| off_line | Delayed `d033f5ea12e44954a83b4d43ec87edd9`: 10.001s vs 10.000s | N/A | N/A | P01=0.0003, P02=0.0017, P03=0.0022, P04=0.0002, P06=0.0968, P07=0.0018, P08=2.0000, P08_processing_duration=0.0003, P09=10.0011, P10=4.3015, P11=4.3038, P12=164.6315, P12_agent_process=136.6229, P12_ppocr_worker_process=164.6315 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2664 | 0 | 2664 | 0 |
| blarglike | 2356 | 0 | 2356 | 0 |
| cavebots | 1649 | 0 | 1649 | 0 |
| off_line | 1953 | 0 | 1953 | 0 |
