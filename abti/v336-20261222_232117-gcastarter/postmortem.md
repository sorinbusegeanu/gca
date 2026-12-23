# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score rose from $0 to $330 by 52.2 s, then plateaued through 70 s; the sampled final frame at 98.8 s shows $0. The run therefore earned kills early but did not sustain or retain a high score. The HUD’s life icons also decline across sampled play frames. Exact causal attribution of score changes to individual actions is unavailable: execution-level score deltas are null and outcome assessments are empty. [health-step-1, health-step-256, health-step-326, health-step-331, gga-1:asteroid_capitalist:328, gga-1:asteroid_capitalist:636, gga-1:asteroid_capitalist:1108, gga-1:asteroid_capitalist:1976]
Evidence: health-step-1, health-step-256, health-step-326, health-step-331, gga-1:asteroid_capitalist:328, gga-1:asteroid_capitalist:636, gga-1:asteroid_capitalist:1108, gga-1:asteroid_capitalist:1976

#### Recovery

One start was recorded at 1.2 s, but it was unconfirmed by the start/restart metrics; a Play click was physically completed later at 80.25–81.23 s. Restart effectiveness is uncertain: no subsequent score gain is visible in the provided samples, and the final frame shows $0. The 28.2 s no-input interval after 71.8 s coincides with a prolonged zero-score period, but the trace does not establish why. [9e93e84cb0054614a8ab287d8cbd2912, ea45eb976900406f8be9d4a23855cd5f, health-step-331, stop-final, gga-1:asteroid_capitalist:1976]
Evidence: 9e93e84cb0054614a8ab287d8cbd2912, ea45eb976900406f8be9d4a23855cd5f, health-step-331, stop-final, gga-1:asteroid_capitalist:1976

#### Execution

All 147 reported script steps completed and were physically confirmed, with no validation or execution failures. Repeated firing and movement-plus-fire patterns occurred during the score-building period, but outcome metrics assessed zero executions, so no specific pattern can be labeled effective or ineffective from correlated per-action evidence. Shooting without movement and movement-only inputs also occurred; their individual contribution is likewise unknown. [trace_metrics.script_execution, trace_metrics.gameplay_outcome_metrics, trace_metrics.input_activity, health-step-71, health-step-236, health-step-256]
Evidence: trace_metrics.script_execution, trace_metrics.gameplay_outcome_metrics, trace_metrics.input_activity, health-step-71, health-step-236, health-step-256

#### Strategic LLM

There were 12 strategic requests, 11 responses, no failed/invalid/timeout responses, and one unanswered request. Average response latency was about 5.22 s. No strategic requests, recommendations, or action correlations were supplied, so recommendation quality and contribution to score cannot be judged. [trace_metrics.strategic_llm, trace_metrics.recommendation_freshness_metrics]
Evidence: trace_metrics.strategic_llm, trace_metrics.recommendation_freshness_metrics

#### OCR

No OCR text regions, recognized failure messages, or strategically classified messages were recorded. No significant instruction or failure message beyond the supplied game controls/objective can be substantiated; the late score reset’s cause is unknown. [trace_metrics.gameplay_failure_metrics, trace_metrics.current_state_metrics]
Evidence: trace_metrics.gameplay_failure_metrics, trace_metrics.current_state_metrics

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be assessed. [trace_metrics.strategic_memory]
Evidence: trace_metrics.strategic_memory

#### Prioritized recommendations

1. Improve sustained survival and score recovery: after the score plateaus around 52 s, reassess the live state and use targeted firing while moving, rather than allowing an extended no-input interval; verify score/lives after each short action batch. This is a priority hypothesis, not proven causality. (evidence: health-step-256, health-step-326, health-step-331, trace_metrics.input_activity, gga-1:asteroid_capitalist:1108, gga-1:asteroid_capitalist:1976)
2. Make restart handling state-verified: confirm the menu is present before clicking Play, then verify active gameplay and score/life HUD afterward. The recorded restart click’s success is not established by a score increase. (evidence: 9e93e84cb0054614a8ab287d8cbd2912, ea45eb976900406f8be9d4a23855cd5f, gga-1:asteroid_capitalist:1976)
3. Add per-action before/after score and health attribution, plus review screenshots around repeated action batches. Current physical execution is well covered, but outcome and score-change coverage are zero, preventing reliable selection of the best aim/movement pattern. (evidence: trace_metrics.gameplay_outcome_metrics, trace_metrics.script_execution, trace_metrics.input_activity)
4. Reduce strategic blind spots by handling or explicitly recovering the one unanswered request, and capture recommendation text plus source-frame/action linkage so strategic value can be evaluated. (evidence: trace_metrics.strategic_llm, trace_metrics.recommendation_freshness_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score finished at 2 (normalized 0.0011), with Floor 1 and Nutrients 2: the run gathered little and did not descend. HUD snapshots show battery falling from 41/50 to 12/50 by 14 s, then restoring to 50/50 by 29 s; later it is 26/50 at 83.4 s and 23/50 at 97.8 s. The supplied metric attributes 27 of 28 indicator changes to actions, but execution-level outcome assessment is absent, so effective versus ineffective actions cannot be reliably assigned. Long directional bursts and repeated idle periods are notable patterns; screenshots alone do not establish what caused each change.
Evidence: gga-1:blarglike:148, gga-1:blarglike:280, gga-1:blarglike:580, gga-1:blarglike:1668, gga-1:blarglike:1956, gga-1:blarglike:1992, health-step-301

#### Recovery

One start was confirmed, but took 43.96 s from the recorded opportunity; no restart was recorded. Despite the game’s stated R restart control, the trace contains a start-r input and later several restart-labeled arrow/R inputs, but the restart metric remains zero. Whether any of those inputs actually restarted the game is uncertain; do not count them as successful recovery.
Evidence: 6654ee4880934578991b5f6aca60e751, df438d24b4bf49b98672f5f94976efe6, 3734d4a5d78c4da8a87f277e8f3976d3, e9e3c29c48554421bf8b505b04d2c76c, e4e86cb88d0c4873abf15fd68a140cdd, a0a0e3c8d2f547b4ae5b2797d6cde085

#### Execution

Execution delivery was mostly reliable: 123 verified steps completed, with zero validation or execution failures, but one pending unconfirmed step. Many eligible executions lack outcome labels; no score/resource deltas are attached at execution level. Repeated same-direction chunks (including 15 left and 14 down) and idle chunks are candidates for waste, not proven failures; repeated movement can be useful if it reaches targets, which cannot be verified from these aggregates.
Evidence: 0120bc94c6064f6c9d81f282d869a3ca, 268fa9e77cd941cb8d57600d6e7c3b50, 817a0b3ffc2548e7b9bb475501c8917a, d6046bf3f1e24ed290cf3d4ee24e768d, gameplay_outcome_metrics, input_activity

#### Strategic LLM

Five requests received five responses without errors (mean latency 3.51 s; p95 5.94 s). The sole shown finding correctly summarized battery, nutrients, stairs, and score incentives, but supplied no recommended scripts; four generic cardinal exploration scripts were registered instead. One late request repeatedly used the same source frame at 32.4 s while selected/executed actions continued through 97.8 s, making the advice stale and its contribution uncertain. No causal link from the response to the final score is established.
Evidence: strategic_llm, 13881994fb56401eae8c9d2908d673d0, gga-1:blarglike:648, explore_right, explore_down, explore_left, explore_up

#### OCR

No OCR text regions, recognized failure messages, or classified failures were recorded. This is absence of telemetry, not proof that no failure message appeared. The game instructions state that battery depletion ends the run and displays a mission-success/restart prompt; the provided screenshots and metrics do not confirm that prompt appeared.
Evidence: gameplay_failure_metrics, current_state_metrics, game_context

#### Memory

The strategic response retained useful mechanics, objective, HUD indicators, and rough spatial landmarks. However, it reported no prior execution history and none of its findings became a targeted recommendation; the shared stale source frame undermines usefulness during later play. Evidence does not show whether this memory persisted beyond the episode.
Evidence: 13881994fb56401eae8c9d2908d673d0, gga-1:blarglike:648, strategic_memory

#### Prioritized recommendations

1. Replace blind cardinal exploration with a screenshot-grounded route: collect nearby flowers/batteries efficiently, then navigate to the visible stairs before battery runs out. Verify each short move before continuing; every move, including wall bumps, costs battery. (evidence: game_context, gga-1:blarglike:148, gga-1:blarglike:280, gga-1:blarglike:1668, explore_down, explore_left)
2. Refresh strategic observations and recommendations during execution; stop replaying scripts derived from the 32.4 s frame when the state has changed, and make the strategist choose target-directed scripts rather than generic cardinal sweeps. (evidence: 13881994fb56401eae8c9d2908d673d0, gga-1:blarglike:648, strategic_memory)
3. Reduce start/recovery delay and confirm lifecycle state immediately after start or restart. The only measured start took about 44 s, consuming much of the episode without verified gameplay. (evidence: 6654ee4880934578991b5f6aca60e751, start_restart_metrics, df438d24b4bf49b98672f5f94976efe6)
4. Capture before/after state and attribute score, battery, nutrients, and floor changes to executions so repeated routes can be distinguished as productive or wasteful; current outcome assessment is zero despite 87 eligible executions. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, executions)

### cavebots

**Status:** complete

#### Gameplay

The run repeatedly clicked inaccessible/invalid cave blocks and explored the map without establishing visible production or defense. Energy rose during the first battle to 89 seconds, then reset after defeat; the restarted battle reached only 3 seconds by the trace end. Evidence does not identify which individual actions caused score changes.
Evidence: health-step-1, health-step-281, health-step-296, health-step-301, stop-final, gga-1:cavebots:436, gga-1:cavebots:1172, gga-1:cavebots:1992

#### Recovery

One restart was physically executed near 96.6–97.2 s, but restart metrics mark it unconfirmed; score reset to 0 at 97.2 s and climbed to 3 by the end. No second restart opportunity is shown. Start/restart effectiveness is therefore uncertain beyond this observed score sequence.
Evidence: 2d55d719eca64e5284264d349ff9a909, health-step-301, stop-final, a4418e0464d44dfaa79cf05dd7536190

#### Execution

Execution reliability was high: 107 of 108 eligible actions were completed and confirmed, with no validation or execution failures; one late click is pending/unverified. Repeated clicks and arrow-key scrolling were common. Visible contextual messages show attempted blocks were unreachable and digging failed; the trace does not establish outcomes for most individual actions. Repeated click bursts merit review rather than being assumed ineffective solely from repetition.
Evidence: step_status_counts, 7859cc336c884722a5b0ef1241c1344f, gga-1:cavebots:436, gga-1:cavebots:1172, gga-1:cavebots:1992

#### Strategic LLM

One strategic request completed successfully in about 1.19 s, with no errors, but there are no supplied recommendation contents, executions linked to recommendations, or strategic performance measurements. Recommendation quality and contribution to score cannot be assessed.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR-recognized failure messages or strategic classifications were recorded. Screenshots nevertheless visibly show “Unreachable block” and “Error: can’t dig here”; whether these were captured elsewhere or missed by OCR is uncertain.
Evidence: gameplay_failure_metrics, gga-1:cavebots:436, gga-1:cavebots:1172, gga-1:cavebots:1992

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be established.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. Prioritize a valid early-game build/defense sequence: use the visible contextual hints and target reachable open-adjacent blocks, then build generators, turrets, and factories as resources allow. This run shows zero iron/stone in sampled frames and no visible established defenses; specific build feasibility is uncertain. (evidence: gga-1:cavebots:4, gga-1:cavebots:436, gga-1:cavebots:668, gga-1:cavebots:1172)
2. On repeated “Unreachable block” or “can’t dig here” feedback, change the target to an adjacent reachable block instead of retrying the same location; validate each attempt against the next observation. (evidence: gga-1:cavebots:436, gga-1:cavebots:1172, gga-1:cavebots:1992, input_activity)
3. After a defeat, verify the battle state and PLAY restart, then immediately apply a revised opening rather than spending the remaining episode time on unverified repeated actions. The restart was followed by only 3 seconds of recorded score by run end. (evidence: 2d55d719eca64e5284264d349ff9a909, health-step-301, stop-final)
4. Capture action-correlated resource/health changes and extract contextual failure text so action effectiveness and strategic value can be measured rather than inferred from screen changes. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, gameplay_failure_metrics)

### off_line

**Status:** complete

#### Gameplay

Score stayed low: final score 4, with a high of 60. Score rose during several runs, then repeatedly reset after apparent deaths/restarts; the long-term issue is surviving on the line, not merely accumulating score briefly. The trace has no assessed action outcomes or direct score/health deltas, so individual steering effectiveness is uncertain.
Evidence: score_progression, benchmark_score, gameplay_outcome_metrics, gga-1:off_line:748, gga-1:off_line:1988

#### Recovery

One start was confirmed but took 17.69 s. Six of six restarts were confirmed in an average 3.31 s; a seventh restart opportunity near 93 s remained unconfirmed. Screens and score sequence support repeated return to the title/death state, though individual restart-causing events cannot be established from pixel changes alone.
Evidence: start_restart_metrics, gga-1:off_line:4, gga-1:off_line:748, gga-1:off_line:1988, executions

#### Execution

Execution plumbing was reliable overall: 158 steps completed, with zero validation or execution failures; 157/158 eligible inputs were physically confirmed, and one final input was unverified. Action pattern was dominated by idle chunks (86 repeated, 17.7–98.1 s); short ArrowUp/ArrowLeft bursts also recurred. Score rises during some intervals, but no action-to-score or health attribution is available, so these patterns cannot be labeled effective or ineffective with confidence. The repeated idle pattern is especially concerning given the objective to stay on the line and avoid hazards.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, score_progression, executions

#### Strategic LLM

Strategic service had 13 requests and 8 responses, with no recorded failures or timeouts; response latency averaged 2.51 s. One valid recommendation explicitly said to stay idle on the line unless forced to move, and that same idle script was selected repeatedly; however, its source screenshot was unavailable and the advice was not validated against outcomes. A later generated `stay_on_line` script alternated left/right for 100 ms each; its contribution is unknown, and execution input confirmation is inconsistent across records.
Evidence: strategic_llm, strategic_memory, strategic_requests, script_changes, executions

#### OCR

No OCR regions or recognized/assessed failure messages were recorded. Thus there is no trace evidence of specific in-game failure text; the title screen itself instructs Space to start, arrows to move, stay on the green line, collect blue health squares, and avoid orange hazards.
Evidence: gameplay_failure_metrics, gga-1:off_line:4

#### Memory

One valid strategic memory retained the core mechanics and a positional snapshot (player at bottom-center/on line, hazards above) and repeated it later. The idle strategy was retained but appears overconfident: it does not account for moving hazards, and no outcome evidence establishes that idling was safe. Later memory noted player near (0.5, 0.85) and the line’s center position, but was based on a source with unavailable screenshot path.
Evidence: strategic_memory, strategic_requests, gga-1:off_line:364, gga-1:off_line:1448

#### Prioritized recommendations

1. Replace long idle stretches with frequent visual checks and small, closed-loop steering corrections to remain on the green line while avoiding orange hazards; test short action intervals before extending them. (evidence: input_activity, gameplay_context, gga-1:off_line:364, gameplay_outcome_metrics)
2. Improve start/restart handling: use the instructed Space key and verify the active gameplay state promptly, reducing the 17.69 s initial start delay and avoiding an unconfirmed late restart. (evidence: start_restart_metrics, gga-1:off_line:4, executions)
3. Make strategic requests use a current, available screenshot and assess recommendation outcomes before reusing advice; specifically do not keep recommending idle without confirming survival and score progress. (evidence: strategic_requests, strategic_memory, gameplay_outcome_metrics)
4. Instrument per-action score/health and before/after visual attribution so steering patterns can be classified rather than inferred from aggregate score resets. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, executions)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is effectively absent across all four games: zero score-change, health-change, resource-change, or pixel-change coverage, despite high physical execution and screenshot coverage. This prevents action-level learning and makes gameplay conclusions depend on sparse samples.
- Lifecycle bookkeeping is inconsistent: asteroid_capitalist and cavebots have an unconfirmed start/restart; blarglike’s one confirmed start took ~44 s with no restart metric; off_line has a confirmed 17.7 s start and six confirmed restarts but a late unconfirmed restart. Add state-based confirmation and shorter lifecycle checks.
- Strategic observations are not reliably tied to current state or executed actions. Blarglike reused a 32.4 s source frame late in the run; off_line reused unvalidated idle advice; other games have absent recommendation-to-execution correlations.
- Failure-message telemetry is missing: OCR/classified-message counts are zero in every game, even where cavebots screenshots visibly show unreachable/digging errors. Treat this as observability failure, not evidence that failures did not occur.

### Game-specific problems

- asteroid_capitalist: Score reached 330 by 52.2 s, plateaued, then sampled score fell to zero after 70 s; survival/score retention and restart verification are the main issues. [health-step-256, health-step-326, health-step-331, stop-final]
- blarglike: Final raw score 2 (normalized 0.0011), no descent, and long start delay (~44 s). Generic repeated directional sweeps were registered instead of target-directed route guidance. [benchmark_score, 6654ee4880934578991b5f6aca60e751, explore_down, explore_left]
- cavebots: Score rose steadily to 89 by ~90 s, then reset and reached only 3 by the end. Screens show invalid/unreachable digging attempts; no visible production/defense was established in sampled frames. [health-step-281, health-step-301, stop-final, gga-1:cavebots:436, gga-1:cavebots:1172]
- off_line: Final score 4 despite a high of 60; repeated score resets indicate poor survival. 86 idle chunks plus repeated short steering bursts show strategy needs tighter feedback, not extended passive play. [benchmark_score, input_activity, score_progression]

### Transferable gameplay knowledge

- Execution delivery is not the current bottleneck: most steps were physically confirmed with no validation or execution failures. Improve state interpretation, target choice, and outcome verification before changing input plumbing.
- Use short closed-loop action batches with a fresh observation and explicit success check; stop or change a repeated action when the state does not improve. This fits blarglike’s battery-limited navigation, cavebots’ invalid-target feedback, off_line’s hazard avoidance, and asteroid_capitalist’s score plateau.
- Treat score progression as a retention/survival signal as well as a peak: off_line and cavebots achieve temporary gains but lose them, while asteroid_capitalist stops accumulating before the sampled reset.
- Do not promote any specific movement/fire/idle pattern as effective from aggregate traces alone; action-level outcome linkage is missing. Confirm candidate patterns with attributed score/resource/health deltas.

### Script consolidation decisions

- Consolidate repeated one-step cardinal movement variants into parameterized direction/duration primitives, but retain distinct game policies: cavebots requires reachable-target actions, blarglike needs objective-directed navigation, and off_line needs small reactive steering.
- Keep start/restart scripts separate from gameplay scripts and require state verification after each lifecycle action; the same key/click must not be treated as universally successful across games.
- Do not retain blarglike’s four generic cardinal sweep scripts as a gameplay strategy without route evidence; preserve only as bounded exploration primitives.
- Do not adopt off_line’s `stay_on_line` alternating left/right script or repeated idle as a default until short-batch outcomes demonstrate survival benefit.

### Prioritized recommendations

- P1 — Fix outcome instrumentation across the harness: record per-action before/after score, health, resources, and state, correlate observations with executions, and extract visible failure text. This unlocks reliable score optimization across all games. [trace_metrics.gameplay_outcome_metrics, objective_indicator_metrics, gameplay_failure_metrics]
- P2 — Replace open-loop/repeated actions with short, observation-grounded loops: blarglike should collect resources and reach stairs before battery depletion; cavebots should change to reachable adjacent blocks after failure feedback and establish early production/defense; off_line should make small hazard-aware corrections; asteroid_capitalist should reassess after the ~52 s plateau and maintain active survival. [game_context, gga-1:cavebots:436, gga-1:cavebots:1172, health-step-256, input_activity]
- P3 — Harden lifecycle handling: reduce the ~44 s blarglike start and ~17.7 s off_line start, confirm gameplay state immediately, and verify restart completion before resuming; prioritize cavebots’ late restart and asteroid_capitalist’s unconfirmed recovery. [6654ee4880934578991b5f6aca60e751, start_restart_metrics, a4418e0464d44dfaa79cf05dd7536190, 9e93e84cb0054614a8ab287d8cbd2912]
- P4 — Require strategic requests to use current, available frames and link advice to subsequent actions and outcomes. Discard stale or unvalidated recommendations rather than replaying generic sweeps or idle behavior. [13881994fb56401eae8c9d2908d673d0, gga-1:blarglike:648, strategic_memory]

## Deterministic evidence and metrics

## asteroid_capitalist — v336-20261222_232117-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v336-20261222_232117-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 28 change(s) across Battery, Nutrients: 3 increased and 25 decreased; maximum values changed in 0 reading(s); 28 change(s) overlap verified script executions. Progress attribution: 0 passive, 27 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 57.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v336-20261222_232117-gcastarter_r01_03_cavebots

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

## off_line — v336-20261222_232117-gcastarter_r01_04_off_line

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

- Average findings length: 59.0 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 43.96s | N/A | 43.96s | 1 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | 17.69s | 3.31s | 5.36s | 7 | 1 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0299 | 10.3239 | 10.3239 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0325 | 10.0360 | 10.0360 | 3 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 12.2772 | 28.9282 | 28.9282 | 11 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
