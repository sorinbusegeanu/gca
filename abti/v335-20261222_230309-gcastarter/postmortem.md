# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score remained 0 throughout the 100-second run. The three confirmed actions were firing-only with no movement; all sampled screenshots still show the title/menu, so gameplay was not visibly entered. Action outcome metrics are unassessed, so firing effectiveness is unknown rather than proven ineffective.
Evidence: benchmark_score, score_progression, executions, gameplay_outcome_metrics, representative_screenshots

#### Recovery

A start opportunity was recorded as started but unconfirmed; no restart was recorded. Repeated shots did not visibly leave the menu in supplied screenshots, but the trace does not establish why.
Evidence: start_restart_metrics, executions, representative_screenshots

#### Execution

Three short left-button holds were physically confirmed with no validation or execution failures. No movement keys were used; afterward, the trace reports a 98.6-second interval requiring visual-state review, so continued execution is not evidenced.
Evidence: script_execution, input_activity, executions

#### Strategic LLM

There were 12 strategic requests, 11 responses, and one unanswered request; response latency averaged about 5.0 seconds. No correlated executions or findings are supplied, so recommendation quality and contribution to score cannot be determined.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics, strategic_requests

#### OCR

No failure messages were detected or recognized; there are no supplied OCR messages. This does not establish that no failure occurred, only that none was captured by these metrics.
Evidence: gameplay_failure_metrics, current_state_metrics, representative_ocr_messages

#### Memory

No strategic memory entries are supplied, so usefulness or retention cannot be assessed.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. Verify the Play-button interaction and confirm an in-game state before proceeding; the recorded start was unconfirmed and every supplied screenshot remains on the menu. (evidence: start_restart_metrics, representative_screenshots)
2. Once gameplay is confirmed, combine movement with aiming and sustained firing at rival ships, then check score/health changes before repeating or adapting the pattern. Current firing-only actions have no measured outcome. (evidence: game_context, executions, gameplay_outcome_metrics, benchmark_score)
3. Capture state and score evidence during the long no-input interval, and retry/restart only if the menu or a life-loss state is confirmed; no restart opportunity or failure message is evidenced here. (evidence: input_activity, start_restart_metrics, gameplay_failure_metrics, current_state_metrics)

### blarglike

**Status:** complete

#### Gameplay

Final raw score was 1 (normalized 0.0011). The run progressed from floor 1 to floor 2, but stayed at score 1 for most of the episode; sparse screenshot checkpoints show the player in changing positions while the score remains nearly flat. Battery was the only tracked indicator: 50 negative versus 2 positive changes. Effective routes and ineffective actions cannot be reliably distinguished because no executions were outcome-assessed and no score/resource changes were linked to individual actions. Repeated same-direction and diagonal key patterns occurred, but their results are unverified.
Evidence: gga-1:blarglike:148, gga-1:blarglike:288, gga-1:blarglike:440, gga-1:blarglike:592, gga-1:blarglike:1588, gga-1:blarglike:1976, gga-1:blarglike:1988

#### Recovery

One start and one restart were confirmed; start took 48.7 s and restart 14.4 s. The restart was faster, but both were slow relative to the 100 s episode. Trace confirms an R keypress, yet evidence does not establish whether it caused the restart or how much score opportunity was lost. The game instructions explicitly say to begin with any key and restart with R after battery depletion.
Evidence: gga-1:blarglike:4, gga-1:blarglike:1588

#### Execution

Execution reliability was high: 116 completed, confirmed steps, no validation or execution failures, and one unverified pending step. However, calls were not necessarily one grid step: diagonal combinations and extended repeated-key chunks were sent despite the game specifying one arrow-key grid step per press, with animating-step presses ignored. No outcome labels permit confident classification of effective versus ineffective patterns; repeated inputs and idle intervals are candidates for review, not proof of failure.
Evidence: 0733c2f5d68c4e6594c64013ca89cb84, 520406025a0b4fb982edd1aedab001a7, a7bc4bfcb4524bb5a8f2a595f89f031b, 28ec881fb7f64787983c892067663195

#### Strategic LLM

The single valid strategic response correctly identified the score objective, battery constraint, nearby pickups/stairs, and need to navigate efficiently. But it generated only generic directional scripts, no recommended script IDs, and did not demonstrate a coordinated route in the recorded execution history; the subsequent selections repeatedly used the same stale source observation. Thus strategic understanding was reasonable, but contribution to score is unproven and appears limited. There were 7 requests and 6 responses; mean response latency was 5.75 s (p95 7.09 s).
Evidence: 78e77e6f80684ac8944976b32af75085, gga-1:blarglike:668, f561b7a4f4d24aef82394b150d85cbd1, 13cef5a1cbea4e7492d90acf51e117af

#### OCR

No OCR-recognized failure messages or current-state failure records were captured, so no in-run failure text can be reported. The supplied game instructions provide the relevant lifecycle instruction: battery reaching zero ends the run and displays “MISSION SUCCESS” with R to restart. Screenshot OCR suggests battery depletion/recovery events may have occurred, but absence of OCR metrics makes exact messages and timing uncertain.
Evidence: gga-1:blarglike:1588, gga-1:blarglike:1976

#### Memory

The strategic response retained useful objective and control context (score = floor × nutrients; battery depletes per move; collect nutrients/batteries then descend). Its execution history was available, but subsequent selections referenced the same observation and no findings were recorded as retained updates. Whether this memory improved play is uncertain.
Evidence: 78e77e6f80684ac8944976b32af75085, gga-1:blarglike:668

#### Prioritized recommendations

1. Replace exploratory/repeated directional inputs with screenshot-grounded path planning: collect reachable nutrients and batteries, then route to stairs before battery depletion; verify each move against the updated board and resource indicators. (evidence: gga-1:blarglike:148, gga-1:blarglike:288, gga-1:blarglike:440, gga-1:blarglike:592)
2. Use exactly one cardinal key press per grid step and wait for animation completion before the next. Avoid simultaneous diagonal keys, repeated long chunks, and idle waits that do not advance the plan. (evidence: gga-1:blarglike:4, 28ec881fb7f64787983c892067663195, a7bc4bfcb4524bb5a8f2a595f89f031b)
3. Shorten and explicitly verify start/restart handling; respond to the displayed terminal prompt with R, then confirm a fresh run before resuming navigation. (evidence: gga-1:blarglike:4, gga-1:blarglike:1588)
4. Refresh strategic state after meaningful moves and make recommendations actionable (a route or next target), rather than reusing one source frame and only registering generic directional scripts. (evidence: 78e77e6f80684ac8944976b32af75085, gga-1:blarglike:668)

### cavebots

**Status:** complete

#### Gameplay

The best observed battle survived 89 s (normalized score 0.1483), then a restart began near the end of the 100 s run and the final battle had reached only 2 s. The play pattern repeatedly clicked rock and issued movement/build inputs without verified outcome coverage; screenshots show “Error: can’t dig here” / “Unreachable block,” and later the Core appears back in its tunnel while resources remain scarce. Thus gameplay progress and defense are poor; individual action effectiveness is mostly unknown.
Evidence: health-step-286, health-step-291, health-step-316, stop-final, gga-1:cavebots:716, gga-1:cavebots:1696, gga-1:cavebots:1976, gga-1:cavebots:1988

#### Recovery

The initial PLAY click was physically confirmed, but start metrics classify the start as unconfirmed and provide no start latency. One restart was recorded as started at 95.2 s; the PLAY click completed at 96.77 s, but no confirmed battle start is recorded before the run ended. Restart effectiveness is therefore uncertain, and late restart timing left little opportunity to improve the best score.
Evidence: start-click-play-6fa75a15877b, restart-click-play-d3794cd8b6dc, health-step-316, stop-final

#### Execution

Execution plumbing was reliable: 99 of 99 verified steps completed, with no validation or execution failures. The dominant pattern was repeated left-clicking (including long repeated sequences), plus arrow-key movement and W/Q inputs; inputs were physically confirmed, but gameplay outcomes were not assessed. A click step remained pending/unverified near the trace end. Repeated dig attempts are plausibly ineffective given the visible error and unreachable-block tooltip, but not every click can be classified from the supplied evidence.
Evidence: step_status_counts, input_activity, 196203222c9e4e7ead6345de2e5f296b, gga-1:cavebots:716, gga-1:cavebots:1696

#### Strategic LLM

One strategic request received one successful response with no findings and about 5.38 s latency. No strategic requests, recommendations, or execution correlations are supplied, so its advice quality or contribution to gameplay cannot be evaluated.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. Screenshots nevertheless visibly show “Error: can’t dig here” and “Unreachable block”; the trace does not establish how many times these messages appeared or which exact actions caused them.
Evidence: gameplay_failure_metrics, gga-1:cavebots:716, gga-1:cavebots:1696

#### Memory

No strategic memory entries were supplied, so retained or useful memory cannot be assessed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Replace repeated blind digging with feedback-gated targeting: dig only a reachable block adjacent to open ground, inspect the result, and stop/re-target immediately when the unreachable/cannot-dig feedback appears. (evidence: gga-1:cavebots:716, gga-1:cavebots:1696, input_activity)
2. Use a score-focused build/defense plan rather than unverified movement and repeated Q/W inputs; inspect resource and building state after each action. The screenshots show Energy but zero Iron and Stone, so the intended generator/turret/bot-factory progression is not evidenced. (evidence: gga-1:cavebots:4, gga-1:cavebots:988, gga-1:cavebots:1976, objective_indicator_metrics)
3. Detect defeat and restart promptly, then verify the new battle clock actually starts; this run spent the restart at about 95 s and only 2 s of the new battle were sampled. (evidence: start_restart_metrics, health-step-316, stop-final)
4. Capture and correlate before/after state, score, resources, and screenshots for repeated actions so useful actions can be distinguished from ineffective ones; current outcome assessment is 0% despite extensive confirmed input. (evidence: gameplay_outcome_metrics, measurement_coverage, input_activity)

### off_line

**Status:** complete

#### Gameplay

Score is very low (final raw 2; normalized 0.0371). It rose to 19 by 9.2 s, briefly reached 29 at 20.4–22.4 s, then was 2 from 23.4 s through the end. Screenshots after that point show the title/start screen, consistent with repeated inactivity or failed continuation, but do not establish why it occurred. Gameplay outcome attribution is unavailable: 0/248 executions assessed and no per-execution score, health, or resource changes recorded. The game instructions say score is time on the green line, blue squares heal, and orange squares rapidly drain health.
Evidence: gga-1:off_line:4, gga-1:off_line:760, gga-1:off_line:1000, gga-1:off_line:1996, health-step-46, health-step-101, health-step-116

#### Recovery

One start opportunity was marked started at 0.8 s, but it was not confirmed in the start/restart metrics; no restarts were counted. Despite 247 confirmed physical executions overall, screenshots at 38–99.8 s remain on the title screen. This supports poor sustained recovery/continuation, but the exact death/restart sequence and whether later Space presses successfully restarted are uncertain. Space actions did execute, but no correlated state confirmation is supplied.
Evidence: 859c60d35c534c819fece92a1af02982, gga-1:off_line:760, gga-1:off_line:1996, 14da5f9c74f243da951c39d46e35ac41, a84148f5037d4740823b76303c86ab77

#### Execution

Physical execution was generally reliable: 247 completed and confirmed steps, zero validation or execution failures; one final left-key action is pending/unverified. Inputs consisted largely of repeated 200 ms directional holds (often combinations), plus repeated idle chunks. The early directional activity coincided with score growth, but no execution-level attribution permits calling any direction effective. Long repeated direction patterns and idle periods occurred while sampled screenshots showed the title screen; these were ineffective at visibly progressing the game in those intervals, though causal attribution is not established.
Evidence: gga-1:off_line:760, gga-1:off_line:1996, bfb8173bbe414f5eaa304ac6a9c4fc5c, health-step-46, health-step-116

#### Strategic LLM

Two strategic requests completed with no errors or timeouts, mean latency 2.23 s (p95 3.29 s). No strategic findings, recommendations, or correlated executions are present, so recommendation quality or contribution cannot be judged; the measured P09 value alone does not show gameplay benefit.
Evidence: P09, strategic_requests

#### OCR

No OCR regions, recognized messages, or failure-message records were produced. Thus no significant runtime instruction or failure message beyond the supplied game instructions can be assessed.
Evidence: ocr

#### Memory

No strategic memory entries or retained-memory evidence were supplied. Whether useful memory existed or persisted is unknown.
Evidence: strategic_memory

#### Prioritized recommendations

1. Prioritize detecting whether the game is on the title screen, active, or dead, and explicitly confirm each Space start/restart before steering; the run spent most sampled late time at the title screen and restart confirmation is absent. (evidence: gga-1:off_line:760, gga-1:off_line:1996, 859c60d35c534c819fece92a1af02982)
2. Replace fixed/repeated directional cycling with short, visually checked steering corrections toward the green line; use blue healing squares when reachable and avoid orange squares, then verify score/health after each action batch. The current trace cannot identify which controls or patterns work. (evidence: gga-1:off_line:4, health-step-101, health-step-116, gameplay_outcome_metrics)
3. Add correlated score/health and before-after state measurements for action batches, and capture OCR/failure text. This is needed to distinguish harmful steering, death, idle/title-screen behavior, and successful recovery rather than infer causality from screenshots alone. (evidence: gameplay_outcome_metrics, current_state_metrics, gameplay_failure_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome observability is the main cross-game defect: execution counts are high and mostly confirmed, but action-linked score/resource/health changes are absent in every game (0% change coverage). This prevents reliable learning and attribution; evidence: benchmark_results.measurement_coverage, deterministic_game_metrics.*.score_and_resources.
- Lifecycle state is not consistently confirmed: starts were unconfirmed in asteroid_capitalist, cavebots, and off_line; blarglike’s confirmed start/restart took 48.7 s and 14.4 s. Add prompt state verification and bounded retries rather than treating physical input completion as successful recovery; evidence: deterministic_game_metrics.*.lifecycle_and_recovery.
- Late pending or unconfirmed actions should not be treated as completed progress: each game has at least one pending/unconfirmed lifecycle or execution item, while scores remain low; evidence: deterministic_game_metrics.*.lifecycle_and_recovery, script_execution_counts.

### Game-specific problems

- asteroid_capitalist: score stayed 0 for 100 s; only three confirmed actions were firing-only and screenshots remained on the menu. Primary issue is failure to establish active gameplay, not demonstrated weapon ineffectiveness; evidence: benchmark_results.asteroid_capitalist, gga-1:asteroid_capitalist:4.
- blarglike: final raw score 1 (normalized 0.0011), with score largely flat and battery changes overwhelmingly negative. Directional/diagonal repetitions were not tied to outcomes; the run lacks verified route execution and resource-aware navigation; evidence: benchmark_results.blarglike, gga-1:blarglike:148, gga-1:blarglike:592.
- cavebots: best battle reached 89 s (normalized 0.1483), then restart began at 95.2 s and only 2 s of new battle were sampled. Visible dig errors/unreachable feedback and scarce resources argue against repeated blind digging; evidence: benchmark_results.cavebots, gga-1:cavebots:716, gga-1:cavebots:1696, stop-final.
- off_line: raw score briefly reached 29, then fell to 2 and remained there; late screenshots show title screen, but cause is unproven. The controller failed to confirm active/dead/title state before continuing repeated steering and idle chunks; evidence: benchmark_results.off_line, gga-1:off_line:760, gga-1:off_line:1996.

### Transferable gameplay knowledge

- Separate input success from game success: a confirmed keypress/click proves delivery, not that a start, restart, move, dig, or attack worked; require visible state or score/resource confirmation before continuing; evidence: deterministic_game_metrics.*.script_execution_counts, lifecycle_and_recovery.
- Use short observe-act-verify loops and refresh observations after meaningful state changes. This is especially important where repeated or diagonal inputs may be ignored (blarglike) or targets may be unreachable (cavebots); evidence: gga-1:blarglike:4, gga-1:cavebots:716.
- Use game-specific objectives rather than generic directional activity: collect nutrients/batteries and reach stairs in blarglike; target reachable blocks and build/defend around observed resources in cavebots; steer toward the green line, healing squares, and away from damaging squares in off_line; evidence: gga-1:blarglike:4, gga-1:cavebots:4, gga-1:off_line:4.

### Script consolidation decisions

- Retain a small reusable low-level library for cardinal movement, click, and explicit lifecycle inputs; these primitives were physically reliable across games, but must not imply semantic success; evidence: deterministic_game_metrics.*.script_execution_counts.
- For blarglike, consolidate duplicated directional scripts into single-cardinal-step actions with animation-aware waits; do not retain diagonal or long repeated-key patterns as default grid movement; evidence: gga-1:blarglike:4, 28ec881fb7f64787983c892067663195.
- Do not promote cavebots’ repeated click sequences or off_line’s directional cycles into reusable macros: neither has action-outcome validation, and cavebots includes visible unreachable feedback; evidence: gga-1:cavebots:716, gga-1:off_line:760.
- Keep asteroid_capitalist’s firing action only as a provisional primitive; defer a gameplay macro until Play is confirmed and firing has measured outcomes; evidence: gga-1:asteroid_capitalist:4.

### Prioritized recommendations

- P1 — Fix harness feedback first: correlate action batches with before/after score, health, resources, and state; capture OCR and screenshots around transitions. Current 0% outcome coverage across all four games makes score-oriented iteration largely blind; evidence: benchmark_results.measurement_coverage, deterministic_game_metrics.*.score_and_resources.
- P2 — Add explicit lifecycle state machine: detect menu/active/terminal state, issue start/restart only when appropriate, and verify transition before gameplay. This targets the 0-score asteroid/off_line runs and the late cavebots restart; evidence: benchmark_results.asteroid_capitalist, benchmark_results.off_line, benchmark_results.cavebots.
- P3 — Replace unguided action repetition with game-specific feedback-gated play: blarglike route nutrients/batteries then stairs using one cardinal step per animation; cavebots stop/re-target on unreachable feedback and inspect resource/build state; off_line make brief green-line corrections while avoiding orange squares; evidence: gga-1:blarglike:4, gga-1:cavebots:716, gga-1:off_line:4.
- P4 — Prioritize cavebots as the strongest near-term scoring opportunity: it attained normalized 0.1483 before an end-of-run restart, materially above other runs. Improve survival/resource progression and restart earlier only after defeat is confirmed; evidence: benchmark_results.cavebots, deterministic_game_metrics.cavebots.lifecycle_and_recovery.
- P5 — Reduce strategic overhead and stale advice: request strategic input only after meaningful state changes and require actionable, current-frame next targets/routes. Existing strategic responses were sparse or uncorrelated with executed actions; evidence: deterministic_game_metrics.*.strategic_request_counts, recommendation_freshness.

## Deterministic evidence and metrics

## asteroid_capitalist — v335-20261222_230309-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v335-20261222_230309-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 53 change(s) across Battery: 2 increased and 50 decreased; maximum values changed in 0 reading(s); 53 change(s) overlap verified script executions. Progress attribution: 0 passive, 52 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 56.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v335-20261222_230309-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy, Stone: 10 increased and 0 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## off_line — v335-20261222_230309-gcastarter_r01_04_off_line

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
| blarglike | 48.66s | 14.41s | 31.53s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | N/A | N/A | N/A | 0 | 1 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.4428 | 10.6386 | 10.6386 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0350 | 80.5505 | 80.5505 | 5 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 10.0021 | 10.0021 | 10.0021 | 1 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
