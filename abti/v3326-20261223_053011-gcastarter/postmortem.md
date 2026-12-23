# Gameplay post-mortem analysis

LLM assessment requests: 4/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** unavailable

Unavailable: ValueError: input_too_large: 1050944 characters after image fitting

### blarglike

**Status:** complete

#### Gameplay

Very low result: raw score 1 (normalized 0.00333). The run reached score 4 by about 19.6 s, then battery depletion/reset was followed by score 1, which remained through 100 s. Trace-backed progress is sparse; only 6 positive vs 72 negative battery changes. Strategy repeatedly described collecting nutrients/batteries and descending, but the run appears to have spent many moves circling or probing without sustained objective progress. Effective actions cannot be reliably labeled: outcome assessment covered 0/88 eligible executions, so specific action success or failure remains uncertain. Repeated directional bursts and wall-bump text are concerning but pixel changes alone do not prove movement or failure.
Evidence: score_progression, benchmark_score, objective_indicator_metrics, gameplay_outcome_metrics, representative_screenshots, gga-1:blarglike:780, gga-1:blarglike:1052

#### Recovery

Start and restart both completed: start took 2.61 s; restart took 9.16 s. The first run reached score 4 before battery reached zero around 39 s; restart occurred around 45.6 s and the second run finished at score 1 with battery 5. Recovery succeeded operationally, but did not restore the earlier score. The unverified final step is not evidence of a failed restart.
Evidence: start_restart_metrics, score_progression, current_state_metrics, execution_metrics

#### Execution

Script execution was mechanically reliable (0 validation or execution failures; 103 completed, 1 unverified), but completion did not establish gameplay effectiveness. Inputs included repeated same-direction and diagonal bursts, including five-action clusters; game instructions say moves during animation are ignored and wall bumps still cost battery. Battery often fell during these sequences, and trace data cannot establish that every input moved the player or collected anything. One early movement raised battery by 2 and another by 4, consistent with pickup effects, but most subsequent sampled movement drained battery. Avoid treating visual change as causal proof.
Evidence: script_execution, input_activity, executions, objective_indicator_metrics, game_context

#### Strategic LLM

16 requests produced 14 responses, with 1 unanswered; mean response latency was about 7.1 s. Recommendations were frequently broad cardinal-direction choices rather than a verifiable route, and some executions were delayed 14.4 s median from source to execution (p95 18.7 s), making spatial advice stale. The findings did capture the score formula, battery cost, and resource priorities, but recommendations to gather items and descend were not converted into an evidenced efficient route; the trace does not prove the recommendations caused the low score.
Evidence: strategic_llm_metrics, recommendation_freshness_metrics, strategic_memory, game_context

#### OCR

OCR captured useful HUD facts such as battery, nutrients, floor/score, and a wall-bump message, but recognized 2,448 text regions and none were strategically classified; all 2,448 awaited assessment. This left text evidence underused. The observed 'Ooof' OCR is consistent with the supplied strategic finding 'You've run into a wall,' but OCR alone is noisy and does not establish every bump.
Evidence: gameplay_failure_metrics, gga-1:blarglike:1052, gga-1:blarglike:780, representative_ocr_messages

#### Memory

Useful retained knowledge included score = floor × nutrients, battery drain on every move including wall bumps, and the need to balance pickups with stairs. However, later findings contradicted earlier floor/player/resource estimates and repeatedly reused generic directions; memory retention did not reliably update the live state or yield a concise action plan. Whether the incorrect position/item descriptions caused the outcome is uncertain.
Evidence: strategic_memory, game_context, current_state_metrics

#### Prioritized recommendations

1. Build and execute a fresh route from each current observation: identify player, passable cells, nearest battery/flower/stairs, then choose the shortest worthwhile path. Re-plan immediately after a bump or unexpected resource change; prioritize reaching stairs with enough battery rather than wandering. (evidence: benchmark_score, game_context, strategic_memory, gga-1:blarglike:1052)
2. Do not issue long repeated directional bursts from one stale screenshot. Use one grid-step presses, wait for animation completion, verify position/resource state, then continue; avoid diagonal simultaneous keys unless their behavior is validated. (evidence: game_context, input_activity, script_execution, recommendation_freshness_metrics)
3. Improve OCR/failure-message triage so battery, nutrients, floor, wall-bump, and terminal/restart text are classified and fed into planning instead of left awaiting assessment. (evidence: gameplay_failure_metrics, objective_indicator_metrics, current_state_metrics)
4. Make strategic recommendations actionable and timely: return a short ordered route with explicit pickup/stairs targets and battery budget; discard recommendations once their source frame is stale. (evidence: strategic_llm_metrics, recommendation_freshness_metrics, strategic_memory)
5. Add outcome labeling for sampled executions using correlated score/resource changes and reviewed before/after screenshots; until coverage improves, keep claims about effective versus ineffective movement explicitly uncertain. (evidence: gameplay_outcome_metrics, executions, representative_screenshots)

### cavebots

**Status:** complete

#### Gameplay

Very low outcome: raw score 99/600 (0.165 normalized) after 100 s; no evidence of a win or meaningful defense. Early digging opened a small tunnel and Stone rose from 0 to 2, but play then fixated on the map boundary, where repeated digging was ineffective. Core movement eventually reached the forest, but little infrastructure followed. Per-execution outcomes are unassessed, so classify effectiveness only where failure text/resource evidence is direct; pixel changes alone do not prove success.
Evidence: benchmark_score, score_progression, objective_indicator_metrics, gameplay_outcome_metrics, gga-1:cavebots:4, gga-1:cavebots:552, gga-1:cavebots:1424, gga-1:cavebots:1992

#### Recovery

Start/restart metrics report zero starts, restarts, and opportunities; no recovery cycle is evidenced. Startup effectiveness is therefore unknown, not demonstrably poor. Battle PLAY timing and any restart after defeat are also unverified.
Evidence: start_restart_metrics, game_context

#### Execution

Execution plumbing was mostly reliable: 83 completed and 1 unverified step, with zero validation or execution failures. Early repeated clicks at the same location coincided with persistent “can't dig here” messages; repeated boundary clicks and late clicks had no recorded score/resource gains. More useful patterns: early digging coincided with Stone reaching 2, and right-click movement ultimately placed the Core in the forest (visible at observation 1424); these results are correlated, not proof that each specific input caused them. The `q` build attempt has no confirmed build/resource outcome. Avoid interpreting pixel changes alone as action success.
Evidence: script_execution, input_activity, objective_indicator_metrics, gameplay_outcome_metrics, gga-1:cavebots:332, gga-1:cavebots:552, gga-1:cavebots:1424, gga-1:cavebots:1992, 11d867ce993246fd8fc8c196360aeaf0

#### Strategic LLM

12 requests produced 11 responses, with one unanswered; response latency averaged 7.44 s (p95 7.96 s). Advice was often directionally relevant (dig near Core, gather Stone, build generator), but poor in execution quality: stale/uncertain spatial context on all 14 correlated executions, delayed action selection by roughly 9.8 s median, and repeated conflicting diagnoses of the Core/boundary. Recommendations kept revisiting terrain that displayed “Unreachable block”/“can't dig here”; generator advice came very late and its result is unknown. Contribution to score is unproven.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_requests, script_changes, gga-1:cavebots:552, gga-1:cavebots:1060, gga-1:cavebots:1964

#### OCR

OCR repeatedly surfaced important instructions and failures: “Hover over things to get contextual hints,” “>> RMB to move here,” “Unreachable block,” and “Error: can't dig here.” The failure-message classifier recorded zero despite these repeated OCR detections (1,404 recognized regions, all awaiting assessment), so failure feedback was not converted into reliable strategic state. OCR frequently duplicated resource/UI text and produced noisy glyphs; trust clear repeated strings over isolated fragments.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:332, gga-1:cavebots:552, gga-1:cavebots:672, gga-1:cavebots:1992

#### Memory

Strategic memory retained useful controls/context (right-click to move, +1 Energy/s, Stone availability, and boundary “indestructible” warnings), and action history was supplied. However, it repeatedly carried forward hypotheses contradicted by later failure evidence—for example, changing guesses about which boundary blocks were diggable—and failed to consolidate “can't dig here” outcomes into a dependable target blacklist. Useful knowledge was present, but retention and correction were weak.
Evidence: strategic_memory, strategic_requests, gameplay_failure_metrics, gga-1:cavebots:552, gga-1:cavebots:672, gga-1:cavebots:968, gga-1:cavebots:1616

#### Prioritized recommendations

1. Use fresh, local visual state before each spatial action; map the Core, open tiles, and indestructible boundary, then stop retrying coordinates after a clear dig failure. Prefer verified adjacent dig targets and confirm result before continuing. (evidence: recommendation_freshness_metrics, gameplay_failure_metrics, gga-1:cavebots:552, gga-1:cavebots:968, gga-1:cavebots:1616)
2. Prioritize the score objective: establish economy and defenses promptly (generator, turret/factory as viable), rather than spending most of the run on exploratory boundary digging. Confirm build placement and resource changes; exact viable build order is uncertain from this trace. (evidence: game_context, score_progression, objective_indicator_metrics, strategic_requests, gga-1:cavebots:1964)
3. Make strategic memory failure-aware: retain confirmed “can't dig here”/indestructible coordinates, separate observations from guesses, and invalidate older spatial plans after camera/Core movement. (evidence: strategic_memory, gameplay_failure_metrics, recommendation_freshness_metrics, gga-1:cavebots:552, gga-1:cavebots:672)
4. Improve OCR-to-control feedback: classify repeated failure messages and instructions, deduplicate persistent HUD text, and surface high-confidence actionable messages to planning. (evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:332, gga-1:cavebots:552)
5. Keep reliable execution checks, but assess outcome with direct state/resource/score evidence rather than visual-difference proxies; explicitly verify whether the generator keypress and late build action succeeded. (evidence: script_execution, gameplay_outcome_metrics, objective_indicator_metrics, 11d867ce993246fd8fc8c196360aeaf0, 14d320aabc9a4b97abb748acf65f6655)

### off_line

**Status:** complete

#### Gameplay

Score was low (raw 36; normalized 0.0679). In this game, score is time spent on the green line. The run repeatedly lost progress: sampled scores drop from 21 at 12.4s to 2 at 13.4s, from 32 at 41.6s to 6 at 43.0s, and from 53 at 78.6s to 4 at 80.4s. Long stretches then accrued little or no score. These score/reset patterns are observed; the precise collision or health-loss causes are uncertain. The trace confirms inputs executed, but provides no assessed action outcomes, health changes, or attributed objective changes.
Evidence: gga-1:off_line:4, health-step-51, health-step-66, health-step-196, health-step-201, health-step-341, health-step-346

#### Recovery

The initial start was confirmed in about 0.8s. Twelve restarts were confirmed, averaging about 4.0s; some took 7.6s and 10.4s. Restarting did permit later scoring—e.g. score rose from 5 to 53 in the 64–73s interval—but recovery consumed substantial time and repeatedly returned to low scores. Space is the explicit start/restart control. Whether every restart was necessary cannot be determined from the supplied evidence.
Evidence: 986ed27ae0f54b4d9d97fe453eff32a2, 1a55004b8927412785ef92a6a2ace273, cabf3a5be5d8427f8c749c788ba561a4, a572dafd8aff4eb2a0b401035bf5fe3b, health-step-286, health-step-326

#### Execution

The trace reports 183 completed steps and no validation or execution failures; most confirmed physical inputs were short 200ms arrow-key actions. It also records five repeated-action clusters, including 11 consecutive Right inputs over about 9.8s and repeated Down+Left and Right+Up sequences. Those patterns sometimes overlap score-building periods, but screenshots/metrics do not establish that a particular input caused the score changes. One late ArrowUp action remained pending/unconfirmed; avoid relying on it as executed.
Evidence: 0273adf76bef499589d0eebdcd6062d8, execution:step_status_counts, execution:repeated_action_candidates, gga-1:off_line:828, gga-1:off_line:1452, 9b3f928d60b047f5b1d196f331d8cd58

#### Strategic LLM

There were 16 requests and 10 responses, with no reported failures, but average response latency was 1.54s and the final recommendation arrived 3.88s after its source observation. It generated four simple directional scripts; none were marked as recommended, and the four selected executions lack assessed outcomes. Strategic contribution to score is therefore unverified. The final finding identified the green-line objective, hazards/healing, and hypothesized short controlled movement; that hypothesis was not validated. The source screenshot was 94.0s, while actions were selected/executed around 97.8–99.6s, making that advice stale for a fast-moving scene.
Evidence: strategic_llm:request_count, strategic_llm:latency_s, ede444de9d074cdfb754e9c47cd2c7b3, gga-1:off_line:1880, recommendation_freshness_metrics:measurements

#### OCR

OCR repeatedly surfaced the essential instructions: stay on green, avoid orange hazards, collect blue healing squares, score is time on the line, move with arrow keys, press Space to start. It reported 1,842 recognized regions but zero detected failure messages; most readings are repeated UI text or noisy fragments, not actionable failure explanations. The game-state failure-message count is also zero, so no specific failure message can be cited.
Evidence: gga-1:off_line:4, gga-1:off_line:108, gga-1:off_line:1992, gameplay_failure_metrics:detected_failure_message_count, current_state_metrics:failure_message_count

#### Memory

The strategic memory retained the correct mechanics and a spatial snapshot (player near the bottom-center line; orange hazards near the top; blue squares to the left), then proposed cautious short moves. This is useful task knowledge, but the direction/safety hypothesis was not backed by measured action outcomes. It noted no prior findings, and no cross-run retention or reuse can be established from this single episode.
Evidence: ede444de9d074cdfb754e9c47cd2c7b3, gga-1:off_line:1880

#### Prioritized recommendations

1. Prioritize continuous line tracking and rapid correction: choose short directional steps from current player-to-line alignment, then verify with a fresh frame. Optimize time on the line; avoid chasing healing squares if that requires leaving the scoring path. Validate directions against outcomes before standardizing them. (evidence: gga-1:off_line:212, gga-1:off_line:604, gga-1:off_line:828, gga-1:off_line:1452, health-step-321)
2. Reduce deaths/restarts by treating orange squares as high-risk and reacting to visible hazards before committing to longer repeated inputs. The run repeatedly fell back to low score after peaks; the exact cause remains uncertain, so test action patterns with before/after score and health evidence. (evidence: gga-1:off_line:4, health-step-66, health-step-201, health-step-346, gameplay_outcome_metrics:evidence_coverage)
3. Improve recovery efficiency: confirm the death/menu state before Space, send one restart input, and verify active play promptly. Target the observed restart latency and avoid repeated attempts while state is unclear. (evidence: start_restart_metrics:restart_average_s, a572dafd8aff4eb2a0b401035bf5fe3b, 986ed27ae0f54b4d9d97fe453eff32a2)
4. Make strategic advice current and outcome-grounded: shorten the observation-to-action loop, assess the registered directional scripts, and defer or refresh recommendations based on stale screenshots. Record score/health deltas to distinguish effective from ineffective actions. (evidence: ede444de9d074cdfb754e9c47cd2c7b3, recommendation_freshness_metrics:measurements, gameplay_outcome_metrics:assessed_percentage)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Score-relevant outcome measurement is too sparse to distinguish effective actions from mere execution: Cavebots reports zero score-change coverage, Off Line only 1.6%, and Blarglike 62.9% despite 0/88 assessed outcomes; treat action-causality claims as unverified. [benchmark_results; deterministic_game_metrics.cavebots; deterministic_game_metrics.off_line; game_assessments.blarglike]
- OCR is not being converted into control state: every game has thousands of recognized regions and zero strategically classified messages, leaving clear instructions, resource changes, and failure text unused. [deterministic_game_metrics.*.failure_messages_and_repeated_actions]
- Strategic control is slow for spatial games: Blarglike actions lag their source by 14.4s median and Cavebots by 9.8s; stale or uncertain spatial context dominates Cavebots recommendations. [deterministic_game_metrics.blarglike.recommendation_freshness; deterministic_game_metrics.cavebots.recommendation_freshness]
- Execution plumbing is generally sound, but a pending, unconfirmed long action in Asteroid Capitalist requested 3s and held only 0.6s; distinguish requested from executed duration and do not assume completion. [deterministic_game_metrics.asteroid_capitalist.script_execution_counts]
- Assessment payload construction is brittle: Asteroid Capitalist assessment failed with input-too-large at 1,050,944 characters, while other requests approached 1M characters and omitted most screenshots/trace details. [game_assessments.asteroid_capitalist; game_assessments.blarglike.request_evidence; game_assessments.cavebots.request_evidence; game_assessments.off_line.request_evidence]

### Game-specific problems

- Asteroid Capitalist: normalized score 0.0747, with score reaching 430 by 61.8s then dropping to zero at 64.8s and ending at 50; one restart is confirmed. Whether the reset followed death or another event is not established. Assessment unavailable, so gameplay diagnosis is limited. [benchmark_results.asteroid_capitalist; deterministic_game_metrics.asteroid_capitalist.lifecycle_and_recovery; game_assessments.asteroid_capitalist]
- Blarglike: normalized score 0.00333; score peaked at 4 then fell to 1 and stayed there, while battery reached zero around 39s and the restart ended at score 1. Route planning did not reliably use current position/resources; outcome attribution remains unassessed. [benchmark_results.blarglike; game_assessments.blarglike.gameplay; game_assessments.blarglike.recovery]
- Cavebots: normalized score 0.165, steadily increasing but with little evidence of economy/defense. The run revisited blocks flagged as unreachable or undiggable and did not verify the late generator attempt. [benchmark_results.cavebots; game_assessments.cavebots.gameplay; game_assessments.cavebots.execution]
- Off Line: normalized score 0.0679; score repeatedly collapsed from 21 to 2, 32 to 6, and 53 to 4. Exact collision causes are unknown, but the policy failed to sustain time on the green line and restarted 12 times. [benchmark_results.off_line; game_assessments.off_line.gameplay; game_assessments.off_line.recovery]

### Transferable gameplay knowledge

- Use authoritative game instructions as compact mechanics: Off Line scores time on green, orange hazards drain health, blue squares restore it, and Space starts/restarts. [gga-1:off_line:4; gga-1:off_line:108; gga-1:off_line:1992]
- Blarglike requires balancing battery-costly movement with resource pickups and stairs; wall bumps still cost battery, and score depends on floor and nutrients. [game_assessments.blarglike.game_context; gga-1:blarglike:1052]
- Cavebots supports right-click movement and contextual hints; “can't dig here” and “Unreachable block” should invalidate a target rather than trigger repeated clicks. [gga-1:cavebots:96; gga-1:cavebots:332; gga-1:cavebots:552]
- For fast-changing spatial tasks, treat a recommendation as expired when its source frame is stale; re-observe before another spatial action. [deterministic_game_metrics.blarglike.recommendation_freshness; deterministic_game_metrics.cavebots.recommendation_freshness]
- Repeated score/resource snapshots and direct failure text are better evidence of progress than pixel change alone; require confirmation before retaining a tactic as successful. [game_assessments.blarglike.execution; game_assessments.cavebots.execution; game_assessments.off_line.execution]

### Script consolidation decisions

- Replace Blarglike's 14 registered directional variants and duration duplicates with four canonical one-step cardinal moves plus a separately gated restart action; preserve only tested durations and require animation/state confirmation before repeating. [deterministic_game_metrics.blarglike.script_changes; game_assessments.blarglike.execution]
- Keep Off Line's four short cardinal scripts as the minimal movement vocabulary; do not standardize a fixed route or hazard-avoidance sequence until directional outcomes are measured. [deterministic_game_metrics.off_line.script_changes; game_assessments.off_line.strategic_llm]
- For Cavebots, consolidate near-duplicate coordinate scripts into parameterized, observation-relative dig/move/build actions; retain separate semantic operations, but reject stale coordinates and blacklist confirmed impossible targets. [deterministic_game_metrics.cavebots.script_changes; game_assessments.cavebots.memory]
- For Asteroid Capitalist, merge the many near-identical aim/fire and movement/fire scripts into a small parameterized aiming controller; remove long holds until duration execution is verified. [deterministic_game_metrics.asteroid_capitalist.script_changes; deterministic_game_metrics.asteroid_capitalist.script_execution_counts]

### Prioritized recommendations

- P1 — Fix outcome instrumentation and closed-loop verification across games: record score/resource/health deltas per executed action and classify clear OCR failures. This is the prerequisite for identifying which tactics improve score, especially in Cavebots and Off Line. [deterministic_game_metrics.*.score_and_resources; deterministic_game_metrics.*.failure_messages_and_repeated_actions; game_assessments.*.execution]
- P2 — Improve the lowest-scoring games first. In Blarglike, plan a fresh, battery-budgeted route to pickups/stairs and stop after a wall bump; in Off Line, prioritize short-step line tracking and hazard avoidance over unverified healing detours. [benchmark_results.blarglike; benchmark_results.off_line; game_assessments.blarglike.recommendations; game_assessments.off_line.recommendations]
- P3 — Make spatial decisions current: shorten the observe–plan–act loop and discard stale plans. This directly addresses Blarglike's 14.4s and Cavebots' 9.8s median source-to-action delays. [deterministic_game_metrics.blarglike.recommendation_freshness; deterministic_game_metrics.cavebots.recommendation_freshness]
- P4 — In Cavebots, stop boundary digging after explicit failure and redirect early toward verified resource/economy/defense actions; confirm builds by resource or state change. [game_assessments.cavebots.gameplay; game_assessments.cavebots.recommendations]
- P5 — In Asteroid Capitalist, investigate the abrupt mid-run score reset and ensure long actions complete or are safely chunked; this run’s 430-to-0 reversal dominates its score ceiling, though its cause is not proven. [benchmark_results.asteroid_capitalist; deterministic_game_metrics.asteroid_capitalist.script_execution_counts]
- P6 — Reduce report payload size with evidence selection and deduplication rather than omitting most useful trace detail; ensure every game gets a usable assessment. [game_assessments.asteroid_capitalist; game_assessments.blarglike.request_evidence; game_assessments.cavebots.request_evidence; game_assessments.off_line.request_evidence]

## Deterministic evidence and metrics

## asteroid_capitalist — v3326-20261223_053011-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `unavailable`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 2 change(s) across lives_count: 1 increased and 1 decreased; maximum values changed in 0 reading(s); 2 change(s) overlap verified script executions. Progress attribution: 0 passive, 2 action-associated, and 0 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2321; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2321.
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

- Average findings length: 86.1 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3326-20261223_053011-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 79 change(s) across Battery: 6 increased and 72 decreased; maximum values changed in 0 reading(s); 79 change(s) overlap verified script executions. Progress attribution: 1 passive, 77 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2448; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2448.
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

- Average findings length: 94.4 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3326-20261223_053011-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 12 change(s) across Energy, Stone: 10 increased and 2 decreased; maximum values changed in 0 reading(s); 12 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1404; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1404.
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

- Average findings length: 99.3 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3326-20261223_053011-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1842; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1842.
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

- Average findings length: 72.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 6.67s | 3.10s | 4.88s | 2 | 0 |
| blarglike | 2.61s | 9.16s | 5.88s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 3.99s | 3.75s | 13 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 184 | 117 | 13 | 0 | 0 |
| blarglike | 210 | 138 | 180 | 0 | 0 |
| cavebots | 167 | 0 | 263 | 0 | 0 |
| off_line | 369 | 7 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/68 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/88 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/77 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/114 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 74/82 (90.2%) | 68/82 (82.9%) | 50/82 (61.0%) | 0/82 (0.0%) | 6/82 (7.3%) | 22/82 (26.8%) |
| blarglike | 97/97 (100.0%) | 88/97 (90.7%) | 61/97 (62.9%) | 0/97 (0.0%) | 82/97 (84.5%) | 34/97 (35.1%) |
| cavebots | 80/80 (100.0%) | 77/80 (96.2%) | 0/80 (0.0%) | 68/80 (85.0%) | 56/80 (70.0%) | 26/80 (32.5%) |
| off_line | 179/184 (97.3%) | 114/184 (62.0%) | 3/184 (1.6%) | 0/184 (0.0%) | 0/184 (0.0%) | 172/184 (93.5%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 68 | 0 | 0 | 0 | 0 | 0 | 0/68 |
| blarglike | 88 | 0 | 0 | 0 | 0 | 0 | 0/88 |
| cavebots | 77 | 0 | 0 | 0 | 0 | 0 | 0/77 |
| off_line | 114 | 0 | 0 | 0 | 0 | 0 | 0/114 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 36 | 8.27s / 9.53s | 5.89s / 10.29s | 14.43s / 18.70s | N/A |
| cavebots | 14 | 8.69s / 9.62s | 0.92s / 2.11s | 9.82s / 10.53s | N/A |
| off_line | 4 | 3.88s / 3.88s | 0.62s / 1.25s | 4.51s / 5.13s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 6 | 8 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0268 | 0.0335 | 0.0335 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0032 | 0.0050 | 0.0050 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0299 | 0.0394 | 0.0394 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0045 | 184 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2347 | 0.4476 | 0.6193 | 184 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0012 | 0.1939 | 0.1939 | 12 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 184 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0014 | 0.0070 | 184 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0308 | 10.2233 | 10.2233 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.3173 | 8.9841 | 8.9841 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.3476 | 9.0116 | 9.0116 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 126.3817 | 173.9159 | 232.6228 | 348 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.2599 | 139.1786 | 232.6228 | 184 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 143.6838 | 181.3254 | 204.3132 | 164 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 8 | 8 |
| asteroid_capitalist | Delayed `c4b8414644bc419aa3701ccf9735ea0a`: 10.223s vs 10.000s | N/A | N/A | P01=0.0234, P02=0.0050, P03=0.0288, P04=0.0002, P06=0.2793, P07=0.1939, P08=3.0000, P08_processing_duration=0.0004, P09=10.2233, P10=7.9418, P11=7.9706, P12=178.1941, P12_agent_process=100.5223, P12_ppocr_worker_process=178.1941 | 1 |
| asteroid_capitalist | Delayed `55a30f7279da4ca799c53080d9d318c8`: 10.165s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0038, P03=0.0349, P04=0.0004, P05=0.0000, P06=0.2290, P07=0.1288, P08=3.0000, P08_processing_duration=0.0005, P09=10.1645, P10=6.8693, P11=6.9042, P12=200.9308, P12_agent_process=100.1984, P12_ppocr_worker_process=200.9308 | 1 |
| asteroid_capitalist | Delayed `0b1d015a583740a68ee2d307ff977356`: 10.164s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0036, P03=0.0330, P04=0.0002, P05=0.0000, P06=0.2021, P07=0.1310, P08=2.0000, P08_processing_duration=0.0004, P09=10.1645, P10=6.3118, P11=6.3448, P12=164.3756, P12_agent_process=112.6774, P12_ppocr_worker_process=164.3756 | 1 |
| asteroid_capitalist | Delayed `ce37a359e1b345ebb84225aaba4e772c`: 10.152s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0050, P03=0.0394, P04=0.0003, P05=0.0000, P06=0.2221, P07=0.1114, P08=3.0000, P08_processing_duration=0.0007, P09=10.1517, P10=8.2003, P11=8.2397, P12=147.0444, P12_agent_process=136.5944, P12_ppocr_worker_process=147.0444 | 1 |
| asteroid_capitalist | Delayed `6665ae4e8e184b0984626986622cbee5`: 10.031s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0030, P03=0.0302, P04=0.0004, P05=0.0000, P06=0.1635, P07=0.0009, P08=3.0000, P08_processing_duration=0.0014, P09=10.0315, P10=7.3173, P11=7.3476, P12=137.3948, P12_agent_process=126.7405, P12_ppocr_worker_process=137.3948 | 1 |
| asteroid_capitalist | Delayed `4937c00b79314b35ac14b7c8c71b5961`: 10.031s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0028, P03=0.0293, P04=0.0003, P05=0.0000, P06=0.2448, P07=0.0010, P08=2.0000, P08_processing_duration=0.0004, P09=10.0308, P10=8.4911, P11=8.5203, P12=134.7795, P12_agent_process=116.6294, P12_ppocr_worker_process=134.7795 | 1 |
| asteroid_capitalist | Delayed `865ff8cc498a4cf995092e9ad036f898`: 10.030s vs 10.000s | N/A | N/A | P01=0.0243, P02=0.0037, P03=0.0283, P04=0.0003, P06=0.2019, P07=0.0010, P08=3.0000, P08_processing_duration=0.0009, P09=10.0302, P12=153.0280, P12_agent_process=101.3484, P12_ppocr_worker_process=153.0280 | 1 |
| asteroid_capitalist | Delayed `12020064a947406a8d1b4fc06e907ebe`: 10.029s vs 10.000s | N/A | N/A | P01=0.0239, P02=0.0034, P03=0.0275, P04=0.0002, P05=0.0000, P06=0.2236, P07=0.0013, P08=2.0000, P08_processing_duration=0.0004, P09=10.0294, P10=8.9841, P11=9.0116, P12=165.3231, P12_agent_process=109.7706, P12_ppocr_worker_process=165.3231 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0339 | 0.0388 | 0.0388 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0030 | 0.0046 | 0.0046 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0369 | 0.0435 | 0.0435 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0009 | 0.0054 | 210 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.2180 | 0.7592 | 0.8891 | 210 |
| blarglike | Event loop scheduling delay (P07) | 0.0011 | 0.4827 | 0.4827 | 16 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 3.0000 | 4.0000 | 210 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0025 | 0.0071 | 210 |
| blarglike | Strategic request interval (P09) | 10.0391 | 10.5193 | 10.5193 | 15 |
| blarglike | Strategic inference duration (P10) | 7.3765 | 8.0774 | 8.0774 | 15 |
| blarglike | Total strategic request duration (P11) | 7.4126 | 8.1154 | 8.1154 | 15 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 138.1848 | 184.9341 | 351.2748 | 407 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.6396 | 156.5009 | 351.2748 | 210 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.8793 | 187.9747 | 201.4522 | 197 |
| blarglike | Delayed strategic requests | N/A | N/A | 13 | 13 |
| blarglike | Delayed `08995ff303974971bc26e0f3b7110b68`: 10.519s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0031, P03=0.0358, P04=0.0003, P05=0.0000, P06=0.4965, P07=0.4827, P08=3.0000, P08_processing_duration=0.0001, P09=10.5193, P10=7.0679, P11=7.1036, P12=168.0462, P12_agent_process=100.1594, P12_ppocr_worker_process=168.0462 | 1 |
| blarglike | Delayed `f1173af70dbb45b8932bf6b8a9ba90c8`: 10.506s vs 10.000s | N/A | N/A | P01=0.0345, P02=0.0034, P03=0.0384, P04=0.0003, P05=0.0000, P06=0.4813, P07=0.4669, P08=3.0000, P08_processing_duration=0.0001, P09=10.5059, P10=7.5261, P11=7.5644, P12=149.6098, P12_agent_process=100.4705, P12_ppocr_worker_process=149.6098 | 1 |
| blarglike | Delayed `0668419e356c41dab6df6fe272dfb672`: 10.243s vs 10.000s | N/A | N/A | P01=0.0343, P02=0.0039, P03=0.0385, P04=0.0003, P06=0.4921, P07=0.2044, P08=2.0000, P08_processing_duration=0.0002, P09=10.2434, P12=179.6273, P12_agent_process=163.8237, P12_ppocr_worker_process=179.6273 | 1 |
| blarglike | Delayed `76fb48446fa843baa2b8715a9cc06322`: 10.241s vs 10.000s | N/A | N/A | P01=0.0388, P02=0.0040, P03=0.0435, P04=0.0005, P05=0.0000, P06=0.5035, P07=0.1971, P08=3.0000, P08_processing_duration=0.0001, P09=10.2410, P10=7.8481, P11=7.8916, P12=168.7868, P12_agent_process=111.4840, P12_ppocr_worker_process=168.7868 | 1 |
| blarglike | Delayed `b90b8b24a0d843c7857af516a2b8e13b`: 10.179s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0023, P03=0.0375, P04=0.0005, P05=0.0000, P06=0.4805, P07=0.1412, P08=3.0000, P08_processing_duration=0.0018, P09=10.1789, P10=7.2175, P11=7.2550, P12=192.4357, P12_agent_process=100.1156, P12_ppocr_worker_process=192.4357 | 1 |
| blarglike | Delayed `c02be374934d4c71b0ea5d3163ca8437`: 10.043s vs 10.000s | N/A | N/A | P01=0.0370, P02=0.0027, P03=0.0401, P04=0.0008, P05=0.0000, P06=0.1816, P07=0.0019, P08=3.0000, P08_processing_duration=0.0006, P09=10.0432, P10=7.4171, P11=7.4572, P12=167.6472, P12_agent_process=100.5838, P12_ppocr_worker_process=167.6472 | 1 |
| blarglike | Delayed `642ec8d79f2645bd89dfe98b161c3b63`: 10.040s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0046, P03=0.0384, P04=0.0002, P05=0.0000, P06=0.1852, P07=0.0011, P08=2.0000, P08_processing_duration=0.0015, P09=10.0401, P10=7.4479, P11=7.4863, P12=170.3935, P12_agent_process=101.2093, P12_ppocr_worker_process=170.3935 | 1 |
| blarglike | Delayed `cf6450ed684147509bc92e699fc65642`: 10.039s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0030, P03=0.0381, P04=0.0003, P05=0.0000, P06=0.4787, P07=0.0004, P08=3.0000, P08_processing_duration=0.0013, P09=10.0391, P10=8.0774, P11=8.1154, P12=169.8033, P12_agent_process=101.3100, P12_ppocr_worker_process=169.8033 | 1 |
| blarglike | Delayed `ff233e1be22745219e8910231eaea5ab`: 10.038s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0030, P03=0.0364, P04=0.0004, P05=0.0000, P06=0.1935, P07=0.0004, P08=2.0000, P08_processing_duration=0.0002, P09=10.0384, P10=6.8697, P11=6.9061, P12=167.2864, P12_agent_process=100.3563, P12_ppocr_worker_process=167.2864 | 1 |
| blarglike | Delayed `43e057bfde2a4fe3aae1358028da0d38`: 10.037s vs 10.000s | N/A | N/A | P01=0.0326, P02=0.0027, P03=0.0356, P04=0.0006, P05=0.0000, P06=0.4630, P07=0.0004, P08=3.0000, P08_processing_duration=0.0010, P09=10.0366, P10=7.4328, P11=7.4684, P12=156.3499, P12_agent_process=101.2475, P12_ppocr_worker_process=156.3499 | 1 |
| blarglike | Delayed `4d034bb119ed488092281eff6b0ea75a`: 10.036s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0035, P03=0.0346, P04=0.0002, P05=0.0000, P06=0.4981, P07=0.0006, P08=3.0000, P08_processing_duration=0.0013, P09=10.0360, P10=7.5222, P11=7.5568, P12=160.1426, P12_agent_process=136.9512, P12_ppocr_worker_process=160.1426 | 1 |
| blarglike | Delayed `d68bcac3817a40f68a3ce9d96befc6c0`: 10.036s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0033, P03=0.0337, P04=0.0003, P05=0.0000, P06=0.1942, P07=0.0012, P08=2.0000, P08_processing_duration=0.0005, P09=10.0358, P10=7.2385, P11=7.2722, P12=187.1438, P12_agent_process=100.4410, P12_ppocr_worker_process=187.1438 | 1 |
| blarglike | Delayed `74ce08c56b1d48b5becfe913233266fa`: 10.000s vs 10.000s | N/A | N/A | P01=0.0338, P02=0.0021, P03=0.0362, P04=0.0003, P05=0.0000, P06=0.0376, P07=0.0011, P08=1.0000, P08_processing_duration=0.0011, P09=10.0005, P10=7.3765, P11=7.4126, P12=179.0529, P12_agent_process=104.2290, P12_ppocr_worker_process=179.0529 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0323 | 0.0362 | 0.0362 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0042 | 0.0078 | 0.0078 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0369 | 0.1701 | 0.1701 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0022 | 0.0042 | 167 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.2046 | 0.8640 | 0.9415 | 167 |
| cavebots | Event loop scheduling delay (P07) | 0.1414 | 0.4276 | 0.4276 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 167 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0016 | 0.0032 | 167 |
| cavebots | Strategic request interval (P09) | 10.2499 | 10.4627 | 10.4627 | 11 |
| cavebots | Strategic inference duration (P10) | 7.5256 | 8.2629 | 8.2629 | 11 |
| cavebots | Total strategic request duration (P11) | 7.6857 | 8.3031 | 8.3031 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 143.1300 | 186.2879 | 216.8919 | 312 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.2180 | 199.0383 | 216.8919 | 167 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 154.2410 | 181.7156 | 203.4242 | 145 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `37c17a805f414552945b9445802c1423`: 10.463s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0041, P03=0.0346, P04=0.0003, P05=0.0000, P06=0.5287, P07=0.4276, P08=2.0000, P08_processing_duration=0.0004, P09=10.4627, P10=7.0173, P11=7.0519, P12=168.1801, P12_agent_process=117.9911, P12_ppocr_worker_process=168.1801 | 1 |
| cavebots | Delayed `b01a0ebc74b748bc85b52668bb719ba7`: 10.454s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0057, P03=0.0345, P04=0.0002, P05=0.0000, P06=0.5355, P07=0.4192, P08=3.0000, P08_processing_duration=0.0004, P09=10.4545, P10=7.6512, P11=7.6857, P12=157.9392, P12_agent_process=116.1226, P12_ppocr_worker_process=157.9392 | 1 |
| cavebots | Delayed `33c85190822f4d1c80e84bcc40e98245`: 10.385s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0034, P03=0.0370, P04=0.0012, P05=0.0000, P06=0.5105, P07=0.3474, P08=1.0000, P08_processing_duration=0.0008, P09=10.3849, P10=7.0446, P11=7.0816, P12=171.0924, P12_agent_process=103.9891, P12_ppocr_worker_process=171.0924 | 1 |
| cavebots | Delayed `1d3074263b8b42e488975dee83860528`: 10.373s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0048, P03=0.0371, P04=0.0003, P06=0.5606, P07=0.3353, P08=3.0000, P08_processing_duration=0.0004, P09=10.3732, P12=196.5801, P12_agent_process=101.9806, P12_ppocr_worker_process=196.5801 | 1 |
| cavebots | Delayed `486b09054f2b416b9e4e1a50c3e60b88`: 10.271s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0060, P03=0.0398, P04=0.0004, P05=0.0000, P06=0.5106, P07=0.2303, P08=3.0000, P08_processing_duration=0.0012, P09=10.2709, P10=7.8354, P11=7.8752, P12=153.3012, P12_agent_process=103.3970, P12_ppocr_worker_process=153.3012 | 1 |
| cavebots | Delayed `863cff8fefb84c30b88ecfbc0ca9ae69`: 10.250s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0043, P03=0.0389, P04=0.0003, P05=0.0000, P06=0.4812, P07=0.2105, P08=2.0000, P08_processing_duration=0.0007, P09=10.2499, P10=8.2351, P11=8.2740, P12=157.2343, P12_agent_process=104.3773, P12_ppocr_worker_process=157.2343 | 1 |
| cavebots | Delayed `54bace4c633944979a79eeeea830edfe`: 10.110s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0034, P03=0.0369, P04=0.0013, P05=0.0000, P06=0.4967, P07=0.0723, P08=1.0000, P08_processing_duration=0.0002, P09=10.1097, P10=7.9582, P11=7.9951, P12=135.4480, P12_agent_process=104.1501, P12_ppocr_worker_process=135.4480 | 1 |
| cavebots | Delayed `4c70185c441a46a28f8d34ffe26efc6c`: 10.042s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0066, P03=0.0402, P04=0.0007, P05=0.0000, P06=0.1138, P07=0.0016, P08=1.0000, P08_processing_duration=0.0008, P09=10.0423, P10=8.2629, P11=8.3031, P12=189.1577, P12_agent_process=101.3378, P12_ppocr_worker_process=189.1577 | 1 |
| cavebots | Delayed `2baadd181732449eac1c946f507f25f3`: 10.036s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0039, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.4989, P07=0.0003, P08=0.0000, P08_processing_duration=0.0002, P09=10.0363, P10=7.1952, P11=7.2307, P12=159.5501, P12_agent_process=173.6584, P12_ppocr_worker_process=159.5501 | 1 |
| cavebots | Delayed `31e29aa2da8d41c792a77dc297f5cb37`: 10.035s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0038, P03=0.0331, P04=0.0003, P05=0.0000, P06=0.5153, P07=0.0015, P08=2.0000, P08_processing_duration=0.0004, P09=10.0352, P10=6.9376, P11=6.9707, P12=153.2137, P12_agent_process=116.0985, P12_ppocr_worker_process=153.2137 | 1 |
| cavebots | Delayed `6594c25e21534f6086d5c68a96a06f74`: 10.034s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0039, P03=0.0327, P04=0.0003, P05=0.0000, P06=0.5057, P07=0.0013, P08=3.0000, P08_processing_duration=0.0010, P09=10.0345, P10=7.1525, P11=7.1853, P12=140.8382, P12_agent_process=105.1400, P12_ppocr_worker_process=140.8382 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0002 | 0.0007 | 0.0007 | 16 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0021 | 0.0021 | 16 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0024 | 0.0024 | 16 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0004 | 369 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| off_line | Gameplay callback duration (P06) | 0.0919 | 0.1783 | 0.2519 | 369 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.3798 | 0.3798 | 16 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 369 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0006 | 0.0054 | 369 |
| off_line | Strategic request interval (P09) | 6.7990 | 10.0004 | 10.0004 | 15 |
| off_line | Strategic inference duration (P10) | 2.0677 | 4.8213 | 4.8213 | 16 |
| off_line | Total strategic request duration (P11) | 2.0688 | 4.8237 | 4.8237 | 16 |
| off_line | Agent/OCR worker CPU utilization (P12) | 127.5445 | 217.3130 | 279.7205 | 720 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.1814 | 134.2210 | 192.2274 | 369 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 163.0210 | 230.3489 | 279.7205 | 351 |
| off_line | Delayed strategic requests | N/A | N/A | 1 | 1 |
| off_line | Delayed `84e9de3aa5b64d21a284da63ac4d89e8`: 10.000s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0021, P03=0.0024, P04=0.0001, P06=0.0969, P07=0.0009, P08=2.0000, P08_processing_duration=0.0004, P09=10.0004, P10=4.8213, P11=4.8237, P12=228.7310, P12_agent_process=112.9940, P12_ppocr_worker_process=228.7310 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2321 | 0 | 2321 | 0 |
| blarglike | 2448 | 0 | 2448 | 0 |
| cavebots | 1404 | 0 | 1404 | 0 |
| off_line | 1842 | 0 | 1842 | 0 |
