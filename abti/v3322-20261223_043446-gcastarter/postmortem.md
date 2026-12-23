# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Final benchmark score was 30 (normalized 0.0503). Score rose to 290 by 58.6s, then the first run ended and score reset to 0 after restart; the second run reached only 30 by 100s. Gameplay was inconsistent: long repeated movement-only stretches and little observed firing, with no per-action outcome assessments, so most action effectiveness remains uncertain. A documented example of a successful score increase is not attributable with confidence to one action because records are sparse and some execution states are pending.
Evidence: benchmark_score.scoring_records, score_progression, gameplay_outcome_metrics, input_activity.repeated_action_candidates_requiring_visual_result_check, representative_screenshots, executions

#### Recovery

The initial Play start and one restart were both confirmed; mean durations were 6.67s and 2.86s respectively. Restart followed a visible end screen showing $290, and the subsequent run began at 0. Recovery worked, but the restarted run earned only 30. No separate failed start/restart is recorded.
Evidence: start_restart_metrics, representative_screenshots, score_progression

#### Execution

Input delivery was broadly reliable: 79 steps completed and confirmed, with no execution failures; however, eight proposed scripts failed validation. Repeated ArrowRight+ArrowUp dominated play, including 30 repeats over 46.8s and 26 over 35.7s, usually without firing. Several strategic scripts were marked pending/unconfirmed and ran for only 200–800ms versus requested 1.0–3.0s, so their intended holds were not verified. Early confirmed fire-key actions preceded score growth, but no causal action attribution is established.
Evidence: script_execution.step_status_counts, script_execution.validation_failure_count, script_execution.rejected_script_ids, script_execution.verified_steps, input_activity.repeated_action_candidates_requiring_visual_result_check, executions

#### Strategic LLM

Strategic guidance correctly identified controls, enemy clusters, and the goal of aiming and firing, but it repeatedly issued generic directional aim/fire variants rather than demonstrably adapting from outcomes. Findings contained contradictory score/life readings (including apparent score resets) and stale spatial descriptions; some source screenshots were unavailable. Eight delayed requests averaged roughly 6–8s response latency, and one request failed with HTTP 502 plus one unanswered request. Recommendation contribution is uncertain: outcome assessment found zero assessed executions, although score gains occurred during the episode.
Evidence: strategic_requests, strategic_memory, gameplay_outcome_metrics, strategic_llm, strategic_performance_metrics.measurements.P10, strategic_performance_metrics.measurements.P11

#### OCR

OCR captured useful menu instructions: WASD/arrows move, mouse aims/shoots; the game objective is to survive and earn bounties by destroying rival ships. Runtime OCR produced many low-confidence symbols and inconsistent HUD readings. There were 2,423 recognized text regions, but zero classified failure messages; thus no failure message is confirmed, and the 2,423 awaiting assessment are not evidence of failures.
Evidence: representative_screenshots, representative_ocr_messages, gameplay_failure_metrics, current_state_metrics

#### Memory

Strategic memory retained controls, enemy locations, score/lives estimates, and prior action history. It was useful as context but not reliably maintained: later findings conflict with deterministic score progression and contain apparent misreads (for example, score $512 and impossible reset interpretations). No evidence establishes that memory improved score; retention quality was mixed.
Evidence: strategic_memory, score_progression, gameplay_outcome_metrics

#### Prioritized recommendations

1. Replace long repeated movement-only loops with a short feedback cycle: aim at a visible enemy group, hold fire while moving, then check score and life state before repeating or changing aim. Score is the objective, and current execution/outcome coverage is insufficient to identify the best direction conclusively. (evidence: game_context, input_activity.repeated_action_candidates_requiring_visual_result_check, gameplay_outcome_metrics, score_progression)
2. Fix strategic-script validation and execution confirmation so valid aim+fire plans actually run for their requested duration; avoid relying on pending/unconfirmed actions as evidence of successful play. (evidence: script_execution.validation_failure_count, script_execution.rejected_script_ids, script_execution.verified_steps)
3. Make strategic recommendations use current, verified score/life and fresh screenshot coordinates, and explicitly compare outcomes before proposing another directional variant; reduce stale generic repetition. (evidence: strategic_memory, strategic_requests, recommendation_freshness_metrics, gameplay_outcome_metrics)
4. Improve score/life OCR validation and reconcile HUD estimates against deterministic score samples before updating strategic memory; classify actual failure messages separately from noisy OCR text. (evidence: gameplay_failure_metrics, current_state_metrics, score_progression, strategic_memory)
5. Reduce strategic response latency and handle HTTP 502/unanswered requests with bounded retries or a safe local fallback so tactical guidance is available sooner. (evidence: strategic_llm, strategic_performance_metrics.measurements.P10, strategic_performance_metrics.measurements.P11)

### blarglike

**Status:** complete

#### Gameplay

Score remained 1 (floor 1 × 1 nutrient); the run did not descend. Movement was active but wandered/repeated directions, while many costly moves produced no recorded score or nutrient gain. Battery evidence confirms some moves cost 1 and others cost several; exact ineffective-move attribution is uncertain because outcome assessment covered 0/89 eligible executions. [gga-1:blarglike:1996, 83454459723b483cbf3a1639e186a608, 8bcd5b436ab84433bcf5df8d3cf5f076]
Evidence: gga-1:blarglike:1996, 83454459723b483cbf3a1639e186a608, 8bcd5b436ab84433bcf5f076

#### Recovery

One start and two restarts were confirmed. Start averaged 1.47 s; restarts averaged 8.46 s, so recovery eventually succeeded but was slow. [f00f4622a5a8402d823edba80da26322, 101cb13290194d32a6a7c553cde2a295, 7414012b2fc745f89036887cc16d2cc1]
Evidence: f00f4622a5a8402d823edba80da26322, 101cb13290194d32a6a7c553cde2a295, 7414012b2fc745f89036887cc16d2cc1

#### Execution

Physical control delivery was reliable overall (100 verified steps completed; no mismatches/failures), but 8 script validations were rejected. Directional inputs, including diagonal multi-key inputs, were physically delivered; repeated long directional bursts and multi-key movement are risky in a one-grid-step-per-press game and appear associated with substantial battery loss, though wall-bumping causality is not proven. [gga-1:blarglike:1996, 8bcd5b436ab84433bcf5df8d3cf5f076, 1fab9c9612d1422dbfa000ad4a092839]
Evidence: gga-1:blarglike:1996, 8bcd5b436ab84433bcf5df8d3cf5f076, 1fab9c9612d1422dbfa000ad4a092839

#### Strategic LLM

Strategic advice correctly identified the battery cost, score formula, and need to gather nutrients and reach stairs. But recommendations were often generic, stale, or internally inconsistent (e.g. repeatedly directing exploration while battery was critically low); 14 correlated executions had median source-to-execution delay 9.73 s, and requested screenshots were sometimes unavailable. Strategic contribution to score is unproven; score stayed 1. [db055cce9d16476aacee4e9191406ecc, 76ff264fec4a0583e3f8a8f6163657, 3edb9c70829b489a8bbf736cfb1bb3ea]
Evidence: db055cce9d16476aacee4e9191406ecc, 76ff264fec4a0583e3f8a8f6163657, 3edb9c70829b489a8bbf736cfb1bb3ea

#### OCR

OCR captured battery and objective text, including Battery: 25/50, Floor:1, score:1, and later the apparent zero-battery mission-success/restart prompt; however 2,391 recognized text regions were awaiting strategic assessment and none were classified strategically. Several OCR strings were noisy, so message interpretation should be cautious. [gga-1:blarglike:232, gga-1:blarglike:692, gga-1:blarglike:1996]
Evidence: gga-1:blarglike:232, gga-1:blarglike:692, gga-1:blarglike:1996

#### Memory

Retained strategic memory included useful mechanics and resource priorities, but persisted inaccurate/contradictory positions and resource counts across responses; later advice still mislocated the player and stairs. Memory usefulness was therefore limited, and exact pickup effects are uncertain from supplied data. [db055cce9d16476aacee4e9191406ecc, 21872bf2e9e2413e9f405bd85a076755, 76ff264fec4a0583e3f8a8f6163657]
Evidence: db055cce9d16476aacee4e9191406ecc, 21872bf2e9e2413e9f405bd85a076755, 76ff264fec4a0583e3f8a8f6163657

#### Prioritized recommendations

1. Replace open-ended wandering with a current-state, grid-aware route to a nearby battery/flower and then the stairs; re-observe and replan after each single step. Avoid repeated same-direction bursts and diagonal key chords unless verified as valid movement. (evidence: gga-1:blarglike:1996, gga-1:blarglike:1640, 1fab9c9612d1422dbfa000ad4a092839)
2. Make strategic requests and execution responsive to fresh observations: reduce the multi-second recommendation lag, require current screenshot availability, and stop executing a plan once its source state is stale or battery is critical. (evidence: 76ff264fec4a0583e3f8a8f6163657, e8148f8dc37f4f739ee280899528c7f8)
3. Fix script validation and outcome instrumentation so accepted actions are assessed against resource/score changes; currently 8 scripts were rejected and no eligible actions received effectiveness labels. (evidence: gga-1:blarglike:1996, 0142c14ade16498aaf34978a00002660)
4. Improve restart handling to recognize the terminal prompt and restart promptly; confirmed restarts worked but took about 8–9 seconds versus 1.47 seconds for start. (evidence: 101cb13290194d32a6a7c553cde2a295, 7414012b2fc745f89036887cc16d2cc1, f00f4622a5a8402d823edba80da26322)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized), far below the 600 s win condition. The run spent most of its time in exploration/repeated clicking and camera scrolling; no turret, factory, or other defensive build is evidenced. Energy rose from 20 to 29, while Stone remained 0; thus the observed progress was mainly passive Energy accumulation, not a demonstrated defense/economy setup. Outcome attribution is weak: 0/73 eligible executions were assessed, despite broad trace coverage.
Evidence: benchmark_score, objective_indicator_metrics, current_state_metrics, gameplay_outcome_metrics, representative_screenshots

#### Recovery

No restart/recovery was observed or confirmed: start_count and restart_count are both 0. The trace therefore does not establish start/restart effectiveness; the 99 s score is the run outcome, not proof of a restart failure.
Evidence: start_restart_metrics, benchmark_score

#### Execution

Physical input execution was generally reliable (78 verified steps completed; no execution failures), but actions were often ineffective or uncertain in game terms. Repeated digging/clicking was accompanied by persistent “can't dig here” and “Unreachable block” text; late digging continued to produce these messages. Clicking the marked forest location did move the Core/viewport into the forest, but later repeated right-clicks did not demonstrate further progress. Two long camera-scroll directions were followed by a mostly empty rock view and further unreachable digging. Pixel changes alone do not prove useful effects.
Evidence: script_execution, gameplay_failure_metrics, current_state_metrics, representative_screenshots, executions, input_activity

#### Strategic LLM

Strategic recommendations were directionally aligned with the objective (reach/build/defend; one recommendation included generator, turret, and factory), but contribution was low or unproven. Responses were slow (mean 7.9 s) against roughly 10 s observation intervals; 3 spatial recommendations were stale and 4 uncertain. Advice repeatedly changed direction or location, and the build recommendations were not observed executed. Some digging advice contradicted later evidence of an indestructible boundary or repeated failed digs. One request was unanswered.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics, script_changes, gameplay_failure_metrics

#### OCR

OCR captured useful hints and repeated failure text, including “can't dig here,” “Unreachable block,” “Outer block (indestructible),” and “RMB to move here.” However, 1,451 recognized regions were all awaiting strategic assessment and none were strategically classified; repeated HUD text dominates. No structured failure-message counts were produced, despite clear OCR evidence of dig failures.
Evidence: gameplay_failure_metrics, representative_ocr_messages, representative_screenshots

#### Memory

Strategic memory retained useful controls, scoring, resource state, and the move-here hint. It also repeatedly preserved uncertain spatial estimates and hypotheses, including that the boundary could be dug and that colored blocks might yield resources, without updating decisively after recurring errors. The supplied memory is strategic context only; persistent transferable memory across runs is not evidenced.
Evidence: strategic_memory, representative_ocr_messages, gameplay_failure_metrics

#### Prioritized recommendations

1. Break the failure loop: after any “can't dig here,” “Unreachable block,” or “indestructible” hint, stop retrying that target; re-localize Core and adjacent diggable blocks from a fresh screenshot, then test one candidate and verify the result before continuing. (evidence: gameplay_failure_metrics, representative_screenshots, script_changes)
2. Replace unverified digging with an economy-to-defense sequence: use contextual hints and build controls to confirm a valid generator/build spot, then build production and east-facing turrets/factories as resources allow. Verify each placement and resource change; no defensive build is evidenced in this run. (evidence: game_context, strategic_requests, objective_indicator_metrics, current_state_metrics)
3. Reduce strategic latency and stale-coordinate risk: shorten the observation/recommendation loop, make spatial recommendations from the current frame, and invalidate plans after camera movement or changed state. (evidence: strategic_llm, recommendation_freshness_metrics)
4. Use OCR for actionable state, not repeated HUD text: classify and deduplicate error/hint messages, and trigger reassessment on new failure text; otherwise prioritize Energy/Stone and build-state changes. (evidence: gameplay_failure_metrics, current_state_metrics, objective_indicator_metrics)
5. Add outcome verification to action assessment. The trace has extensive physical and resource/pixel coverage but zero assessed execution outcomes; classify whether each action actually dug, moved, built, or failed before retaining it as a useful pattern. (evidence: gameplay_outcome_metrics, executions)

### off_line

**Status:** complete

#### Gameplay

Very low normalized score (0.0576); play repeatedly ended and restarted, with the final observed score 7 despite a visible high score of 45. Score advances were intermittent, and many execution outcomes are unassessed, so individual steering effectiveness cannot be established reliably. The objective is to remain on the green line, avoid orange hazards, and collect blue healing squares.
Evidence: gga-1:off_line:1992, gga-1:off_line:1996, gga-1:off_line:1892, health-step-411

#### Recovery

The initial start was confirmed in about 0.80 s. Fifteen of fifteen restarts were confirmed, averaging 2.71 s; two took over 6.8 s, so recovery worked but was sometimes slow. Frequent resets indicate repeated short runs, though the trace does not establish the exact cause of each death.
Evidence: 2782a1c886949818931595393185ae3, cb6dd768cc7f446c94fcc150e97ebc7b, 4c922a357186431ea5d8343db317d21d, 9eb58d2603f84b67a1f3a7c72248ddbc

#### Execution

Execution plumbing was mostly reliable: 194 steps completed with no validation or execution failures, and inputs were generally physically confirmed. Actions were usually short 200 ms taps, often repeated in the same direction; some intervals were idle. However, there are no assessed action outcomes or score/health deltas tied to executions, so these patterns cannot be labeled effective or ineffective with confidence. One final action remained pending at trace end.
Evidence: 006b5f6d81e54742b0e4f0bb076b0dfd, d458504684dc44cdbb578a97436291b9, gga-1:off_line:1992, gga-1:off_line:1996

#### Strategic LLM

Sixteen strategic requests produced four responses, with no reported failures or timeouts; zero findings were recorded and no responses are supplied to assess recommendation quality or contribution. Recommendations could not be correlated to executions, so strategic impact is unknown.
Evidence: 6112a46999bc4315883d76f2197ece91, cb7a801b19b84858a2ead879dc8de762

#### OCR

The clearest instructions repeatedly state to stay on the green line, avoid orange squares, collect blue squares for health, and use arrow keys; the score is time spent on the line. OCR also captured “press space to start” during ended states. No failure messages were detected; repeated OCR of instructions and noisy fragments do not provide a reliable failure diagnosis.
Evidence: gga-1:off_line:4, gga-1:off_line:288, gga-1:off_line:1992

#### Memory

No strategic-memory entries were supplied, so useful retained memory cannot be verified. The task instructions were nevertheless repeatedly visible via OCR, but that is not evidence they were stored or reused as memory.
Evidence: gga-1:off_line:4, gga-1:off_line:1992

#### Prioritized recommendations

1. Prioritize a feedback-driven survival controller: localize the player, green line, hazards, and healing squares; steer toward the line and away from orange hazards, using short actions followed by visual rechecks. Verify gains against score and survival duration, not pixel change alone. (evidence: gga-1:off_line:1992, gga-1:off_line:1996, health-step-411)
2. Replace long repeated same-direction batches with adaptive steering: after each brief tap, reassess position and alter direction when needed. Current evidence supports repeated taps but not their individual outcomes, so validate this change experimentally. (evidence: gga-1:off_line:1992, gga-1:off_line:1996)
3. Improve run persistence before optimizing pickups: investigate why 15 restarts occurred and reduce recovery delays, especially the 7.24 s and 6.84 s cases. Preserve time on the line; pursue blue healing squares when safely reachable. (evidence: cb6dd768cc7f446c94fcc150e97ebc7b, 4c922a357186431ea5d8343db317d21, gga-1:off_line:4)
4. Instrument outcome attribution for future runs: correlate each executed input with before/after score, line position, health, and state. Current outcome assessment is 0/132 despite substantial screenshots and physical-input coverage, preventing evidence-based identification of good or bad action patterns. (evidence: gga-1:off_line:1992, gga-1:off_line:1996)

## Cross-game assessment

**Status:** complete

### Common harness defects

- All games show a major action-outcome attribution gap: 0 assessed executions reported for asteroid, blarglike, cavebots, and off_line. This blocks reliable learning from actions and weakens causal gameplay claims. [gameplay_outcome_metrics]
- OCR text is not being strategically triaged: thousands of recognized regions per game remain awaiting assessment, while failure counts stay zero even where Cavebots OCR repeatedly reports unreachable/indestructible targets. [gameplay_failure_metrics]
- Strategic requests are slow relative to the roughly 10-second observation cadence in asteroid, blarglike, and cavebots; advice can arrive stale. Some responses fail or go unanswered, and screenshots are often omitted from requests. [strategic_requests, strategic_performance_metrics.measurements.P10, strategic_performance_metrics.measurements.P11, recommendation_freshness_metrics, request_evidence]
- Script validation is poor in three games (8 rejected in asteroid and blarglike; 13 in cavebots), despite generally reliable physical execution. This wastes planning effort and encourages unverified or fallback actions. [script_execution.validation_failure_count, script_execution.rejected_script_ids]

### Game-specific problems

- Asteroid Capitalist: score reached 290, then reset after a confirmed restart and ended at 30; repeated movement-heavy play and unconfirmed short executions of longer aim/fire scripts make the restart strategy and attack effectiveness unclear. Final deterministic state score 530 conflicts with benchmark score 30, so score sources require reconciliation before memory updates. [score_progression, benchmark_score, lifecycle_and_recovery, script_execution.verified_steps, current_state_metrics]
- Blarglike: benchmark score stayed 1 and floor stayed 1; battery was 46/50 late, while repeated direction changes and stale exploration advice did not yield measurable progression. Battery cost is observed, but attributing losses to wall bumps or particular moves is not justified without outcomes. [benchmark_score, current_state_metrics, recommendation_freshness_metrics, gameplay_outcome_metrics]
- Cavebots: score rose steadily to 99 seconds but remained far below the 600-second win condition; Energy reached 29 while Stone remained 0, and no defensive build was evidenced. Repeated unreachable/indestructible dig text indicates target-selection failure; slow spatial advice frequently referenced stale or uncertain locations. [benchmark_score, current_state_metrics, representative_ocr_messages, recommendation_freshness_metrics]
- Off_line: final score was 7 despite an observed high score of 45; 15 confirmed restarts indicate repeated short attempts, with score falling/resetting between runs. Steering efficacy and death causes remain unknown because outcomes were not linked to actions. [benchmark_score, score_progression, lifecycle_and_recovery, gameplay_outcome_metrics]

### Transferable gameplay knowledge

- Prefer short actions followed by fresh observation and state verification: this is a safe general control pattern, but the evidence supports it as a testable approach rather than proven score improvement. [gameplay_outcome_metrics, recommendation_freshness_metrics]
- Use explicit game mechanics as priors, then validate locally: blarglike needs battery-aware nutrient/stairs routing; Cavebots needs reachable-resource and build progression; off_line rewards time on the green line while avoiding orange hazards and seeking blue healing; Asteroid requires aiming/firing at enemies while surviving. [representative_ocr_messages, game_context]
- Distinguish verified physical execution from gameplay success. Most inputs were delivered correctly, yet delivery alone did not establish movement, digging, combat, or score gain. [script_execution.step_status_counts, gameplay_outcome_metrics]

### Script consolidation decisions

- Blarglike: retain one canonical single-direction, one-step movement action per direction; drop separate explore/move duplicates and multi-step bursts until their gameplay effects are proven. Reject diagonal chords as default movement. [script_changes, script_execution.rejected_script_ids]
- Cavebots: replace coordinate-tweak dig variants with a parameterized, observation-grounded click on a freshly confirmed adjacent diggable target; retain core movement/scroll and build actions only after validation and resource/state confirmation. [script_changes, representative_ocr_messages]
- Asteroid: consolidate directional aim/fire variants into one aim-at-target plus fire-and-move primitive with target coordinates and bounded duration; remove near-duplicate directional scripts that had zero selections or failed validation. [script_changes, script_execution.rejected_script_ids]
- Off_line: retain a minimal four-direction tap primitive and space-start action; avoid proliferating fixed directional sequences until per-tap position, hazard, health, and score outcomes can validate them. [script_execution.verified_steps, script_changes]

### Prioritized recommendations

- P1 — Close the outcome loop across all games: record before/after score, resources, health, position, and lifecycle for each confirmed action, and classify action success/failure. Without this, strategy tuning is guesswork. [gameplay_outcome_metrics, script_execution.verified_steps]
- P2 — Fix the largest game-specific score bottlenecks: Cavebots should stop retries on unreachable/indestructible targets and verify an economy-to-defense build sequence; Blarglike should use single-step battery-aware routing toward nutrients/stairs; Off_line should steer adaptively to remain on the green line; Asteroid should use verified target-directed firing rather than repeated movement-only loops. [representative_ocr_messages, current_state_metrics, input_activity, game_context]
- P3 — Enforce freshness: discard spatial plans after movement/camera changes and require a current screenshot/state before execution; shorten request-to-action delay or use a safe local fallback. This is especially important where source-to-execution delays approach 10–20 seconds. [recommendation_freshness_metrics, strategic_requests]
- P4 — Repair script validation and execution confirmation; require actual requested hold duration and confirmed completion before treating a plan as executed. This is especially material for Asteroid’s truncated pending aim/fire actions. [script_execution.validation_failure_count, script_execution.verified_steps]
- P5 — Improve OCR triage and score reconciliation: deduplicate stable HUD text, surface actionable failure hints, and reconcile benchmark score with deterministic state (notably Asteroid’s 30 versus latest state 530) before strategic memory is updated. [gameplay_failure_metrics, benchmark_score, current_state_metrics]
- P6 — Reduce restart waste after the control loop is improved: Off_line has 15 restarts and Blarglike two relatively slow restarts; measure score gained per run and restart only on verified terminal state rather than treating recovery speed as the primary fix. [lifecycle_and_recovery, benchmark_score]

## Deterministic evidence and metrics

## asteroid_capitalist — v3322-20261223_043446-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2423; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2423.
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

- Average findings length: 68.1 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3322-20261223_043446-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 79 change(s) across Battery: 7 increased and 72 decreased; maximum values changed in 2 reading(s); 79 change(s) overlap verified script executions. Progress attribution: 0 passive, 72 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2391; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2391.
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

- Average findings length: 90.1 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3322-20261223_043446-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1451; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1451.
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

- Average findings length: 97.6 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3322-20261223_043446-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1628; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1628.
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
| asteroid_capitalist | 6.67s | 2.86s | 4.77s | 2 | 0 |
| blarglike | 1.47s | 8.46s | 6.13s | 3 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 2.71s | 2.60s | 16 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 189 | 123 | 0 | 0 | 0 |
| blarglike | 208 | 127 | 247 | 0 | 0 |
| cavebots | 177 | 0 | 289 | 0 | 0 |
| off_line | 390 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/73 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/89 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/73 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/132 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 79/87 (90.8%) | 73/87 (83.9%) | 55/87 (63.2%) | 0/87 (0.0%) | 0/87 (0.0%) | 25/87 (28.7%) |
| blarglike | 99/101 (98.0%) | 89/101 (88.1%) | 62/101 (61.4%) | 0/101 (0.0%) | 82/101 (81.2%) | 35/101 (34.7%) |
| cavebots | 76/77 (98.7%) | 73/77 (94.8%) | 0/77 (0.0%) | 64/77 (83.1%) | 55/77 (71.4%) | 26/77 (33.8%) |
| off_line | 192/195 (98.5%) | 132/195 (67.7%) | 0/195 (0.0%) | 0/195 (0.0%) | 0/195 (0.0%) | 184/195 (94.4%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 73 | 0 | 0 | 0 | 0 | 0 | 0/73 |
| blarglike | 89 | 0 | 0 | 0 | 0 | 0 | 0/89 |
| cavebots | 73 | 0 | 0 | 0 | 0 | 0 | 0/73 |
| off_line | 132 | 0 | 0 | 0 | 0 | 0 | 0/132 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 14 | 2.95s / 8.72s | 3.90s / 11.61s | 9.73s / 16.89s | N/A |
| cavebots | 9 | 8.76s / 10.47s | 1.59s / 9.29s | 10.03s / 19.76s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 3 | 4 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0275 | 0.0343 | 0.0343 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0036 | 0.0056 | 0.0056 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0318 | 0.0361 | 0.0361 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0006 | 0.0048 | 189 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2343 | 0.4810 | 0.6740 | 189 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0016 | 0.1904 | 0.1904 | 12 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 5.0000 | 189 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0035 | 0.0138 | 189 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0334 | 10.2231 | 10.2231 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.3392 | 8.7030 | 8.7030 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.3713 | 8.7362 | 8.7362 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 125.5108 | 173.2252 | 236.2439 | 358 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.2422 | 135.8597 | 236.2439 | 189 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 143.6873 | 179.0685 | 190.7791 | 169 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 8 | 8 |
| asteroid_capitalist | Delayed `958008d6b84c485eba2818c9fe3ac9dc`: 10.223s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0036, P03=0.0321, P04=0.0002, P05=0.0000, P06=0.2459, P07=0.1904, P08=2.0000, P08_processing_duration=0.0004, P09=10.2231, P10=7.3392, P11=7.3713, P12=169.9039, P12_agent_process=131.2225, P12_ppocr_worker_process=169.9039 | 1 |
| asteroid_capitalist | Delayed `810be612b31f4a7b97b42c96ed0e3c9c`: 10.160s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0044, P03=0.0331, P04=0.0002, P05=0.0000, P06=0.2913, P07=0.1260, P08=3.0000, P08_processing_duration=0.0018, P09=10.1597, P10=6.5613, P11=6.5944, P12=186.9171, P12_agent_process=101.2471, P12_ppocr_worker_process=186.9171 | 1 |
| asteroid_capitalist | Delayed `3129e5c0531d49d5a9808f1ac4e22dee`: 10.147s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0035, P03=0.0298, P04=0.0003, P05=0.0000, P06=0.2676, P07=0.1164, P08=2.0000, P08_processing_duration=0.0004, P09=10.1470, P10=8.3763, P11=8.4061, P12=140.9106, P12_agent_process=100.3657, P12_ppocr_worker_process=140.9106 | 1 |
| asteroid_capitalist | Delayed `2857091c7f0e489bbbeb0e25e6926b65`: 10.131s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0056, P03=0.0332, P04=0.0002, P05=0.0000, P06=0.2749, P07=0.0968, P08=4.0000, P08_processing_duration=0.0005, P09=10.1308, P10=8.7030, P11=8.7362, P12=137.4414, P12_agent_process=100.2210, P12_ppocr_worker_process=137.4414 | 1 |
| asteroid_capitalist | Delayed `dd000ac5612e499e8466278d15634f4c`: 10.073s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0037, P03=0.0318, P04=0.0004, P05=0.0000, P06=0.1419, P07=0.0406, P08=1.0000, P08_processing_duration=0.0022, P09=10.0730, P10=7.6801, P11=7.7119, P12=138.0134, P12_agent_process=101.7045, P12_ppocr_worker_process=138.0134 | 1 |
| asteroid_capitalist | Delayed `bcfb4946e4af4c8ab3558a1faa88a0d6`: 10.033s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0037, P03=0.0321, P04=0.0004, P06=0.2300, P07=0.0008, P08=2.0000, P08_processing_duration=0.0006, P09=10.0334, P12=156.6049, P12_agent_process=135.4398, P12_ppocr_worker_process=156.6049 | 1 |
| asteroid_capitalist | Delayed `75531ab5439f465ba8d37ddef732ffc6`: 10.033s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0054, P03=0.0317, P04=0.0002, P05=0.0000, P06=0.2577, P07=0.0007, P08=2.0000, P08_processing_duration=0.0006, P09=10.0329, P10=5.9169, P11=5.9487, P12=151.2855, P12_agent_process=100.6161, P12_ppocr_worker_process=151.2855 | 1 |
| asteroid_capitalist | Delayed `e5ffc50d3ccf41ee8a9f507a0ca7beef`: 10.031s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0026, P03=0.0305, P04=0.0002, P05=0.0000, P06=0.1500, P07=0.0002, P08=3.0000, P08_processing_duration=0.0005, P09=10.0313, P10=7.6648, P11=7.6953, P12=153.1532, P12_agent_process=100.3106, P12_ppocr_worker_process=153.1532 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0331 | 0.0399 | 0.0399 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0030 | 0.0054 | 0.0054 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0369 | 0.0437 | 0.0437 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0056 | 208 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 15 |
| blarglike | Gameplay callback duration (P06) | 0.2734 | 0.8297 | 0.9059 | 208 |
| blarglike | Event loop scheduling delay (P07) | 0.0013 | 0.4067 | 0.4067 | 16 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 3.0000 | 4.0000 | 208 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0022 | 0.0034 | 208 |
| blarglike | Strategic request interval (P09) | 10.0395 | 10.4456 | 10.4456 | 15 |
| blarglike | Strategic inference duration (P10) | 7.2230 | 9.2279 | 9.2279 | 16 |
| blarglike | Total strategic request duration (P11) | 7.2591 | 9.2688 | 9.2688 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 132.9847 | 187.6405 | 295.4854 | 402 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.4659 | 158.4983 | 200.4833 | 208 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 160.2003 | 192.4828 | 295.4854 | 194 |
| blarglike | Delayed strategic requests | N/A | N/A | 12 | 12 |
| blarglike | Delayed `e8148f8dc37f4f739ee280899528c7f8`: 10.446s vs 10.000s | N/A | N/A | P01=0.0352, P02=0.0028, P03=0.0383, P04=0.0003, P05=0.0000, P06=0.5247, P07=0.4067, P08=3.0000, P08_processing_duration=0.0012, P09=10.4456, P10=7.8977, P11=7.9360, P12=149.1360, P12_agent_process=115.6933, P12_ppocr_worker_process=149.1360 | 1 |
| blarglike | Delayed `76ff264fecfc4a0583e3f8a8f6163657`: 10.330s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0036, P03=0.0363, P04=0.0002, P05=0.0000, P06=0.5032, P07=0.2926, P08=3.0000, P08_processing_duration=0.0012, P09=10.3296, P10=7.3440, P11=7.3803, P12=157.7761, P12_agent_process=100.1071, P12_ppocr_worker_process=157.7761 | 1 |
| blarglike | Delayed `7fffaf1b4ee0455fa25ad9411f3aa5f2`: 10.319s vs 10.000s | N/A | N/A | P01=0.0358, P02=0.0036, P03=0.0398, P04=0.0003, P05=0.0000, P06=0.3229, P07=0.2781, P08=3.0000, P08_processing_duration=0.0002, P09=10.3188, P10=7.5751, P11=7.6149, P12=295.4854, P12_agent_process=109.5163, P12_ppocr_worker_process=295.4854 | 1 |
| blarglike | Delayed `e91db780eed545769077a8aa2054a4b4`: 10.277s vs 10.000s | N/A | N/A | P01=0.0350, P02=0.0054, P03=0.0409, P04=0.0002, P05=0.0000, P06=0.4784, P07=0.2355, P08=3.0000, P08_processing_duration=0.0013, P09=10.2768, P10=9.2279, P11=9.2688, P12=146.9199, P12_agent_process=100.2322, P12_ppocr_worker_process=146.9199 | 1 |
| blarglike | Delayed `21872bf2e9e2413e9f405bd85a076755`: 10.273s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0016, P03=0.0297, P04=0.0002, P05=0.0000, P06=0.4582, P07=0.2882, P08=3.0000, P08_processing_duration=0.0001, P09=10.2728, P10=6.5520, P11=6.5817, P12=161.6820, P12_agent_process=100.2906, P12_ppocr_worker_process=161.6820 | 1 |
| blarglike | Delayed `378111a2bff04f4eb07ce2933237b4fa`: 10.173s vs 10.000s | N/A | N/A | P01=0.0399, P02=0.0033, P03=0.0437, P04=0.0002, P05=0.0000, P06=0.5037, P07=0.1283, P08=2.0000, P08_processing_duration=0.0004, P09=10.1725, P10=7.0527, P11=7.0965, P12=138.4070, P12_agent_process=100.0553, P12_ppocr_worker_process=138.4070 | 1 |
| blarglike | Delayed `e74c2a8f89e04ccb9f50a3b543666615`: 10.040s vs 10.000s | N/A | N/A | P01=0.0338, P02=0.0038, P03=0.0384, P04=0.0003, P06=0.1451, P07=0.0009, P08=3.0000, P08_processing_duration=0.0001, P09=10.0398, P10=7.8716, P11=7.9100, P12=170.4135, P12_agent_process=127.8657, P12_ppocr_worker_process=170.4135 | 1 |
| blarglike | Delayed `def17b49b72f4be4bfe519647a3ca8b1`: 10.039s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0034, P03=0.0385, P04=0.0003, P05=0.0000, P06=0.5140, P07=0.0005, P08=3.0000, P08_processing_duration=0.0025, P09=10.0395, P10=7.1238, P11=7.1624, P12=163.5168, P12_agent_process=108.6916, P12_ppocr_worker_process=163.5168 | 1 |
| blarglike | Delayed `a39a730c211948ea8bc41642db86dffa`: 10.039s vs 10.000s | N/A | N/A | P01=0.0338, P02=0.0031, P03=0.0374, P04=0.0005, P05=0.0000, P06=0.4734, P07=0.0005, P08=3.0000, P08_processing_duration=0.0013, P09=10.0388, P10=7.5532, P11=7.5906, P12=172.1485, P12_agent_process=164.1999, P12_ppocr_worker_process=172.1485 | 1 |
| blarglike | Delayed `cd3783e0aac741878dbe4ab339db1f38`: 10.036s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0031, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.1424, P07=0.0004, P08=3.0000, P08_processing_duration=0.0002, P09=10.0361, P10=8.2088, P11=8.2439, P12=148.0864, P12_agent_process=171.9464, P12_ppocr_worker_process=148.0864 | 1 |
| blarglike | Delayed `fe1c9d9966c24df1b826203b791424c1`: 10.034s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0030, P03=0.0336, P04=0.0004, P05=0.0000, P06=0.4739, P07=0.0002, P08=3.0000, P08_processing_duration=0.0001, P09=10.0344, P10=7.3222, P11=7.3558, P12=167.1661, P12_agent_process=100.3860, P12_ppocr_worker_process=167.1661 | 1 |
| blarglike | Delayed `db055cce9d16476aacee4e9191406ecc`: 10.005s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0026, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.0360, P07=0.0018, P08=2.0000, P08_processing_duration=0.0001, P09=10.0046, P10=2.6877, P11=2.7231, P12=174.9766, P12_agent_process=104.0182, P12_ppocr_worker_process=174.9766 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0301 | 0.0364 | 0.0364 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0045 | 0.0082 | 0.0082 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0354 | 0.5315 | 0.5315 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0022 | 0.0054 | 177 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1885 | 0.7876 | 1.0036 | 177 |
| cavebots | Event loop scheduling delay (P07) | 0.0012 | 0.3722 | 0.3722 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 177 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0017 | 0.0032 | 177 |
| cavebots | Strategic request interval (P09) | 10.0373 | 10.5328 | 10.5328 | 11 |
| cavebots | Strategic inference duration (P10) | 7.7529 | 9.2778 | 9.2778 | 11 |
| cavebots | Total strategic request duration (P11) | 7.8814 | 9.3081 | 9.3081 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 142.4306 | 197.5712 | 210.6232 | 333 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.8049 | 199.6818 | 210.6232 | 177 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 154.2951 | 183.7060 | 209.0091 | 156 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `bdcb2a2a30354f76a14d9727c61decf2`: 10.533s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0043, P03=0.5315, P04=0.0003, P05=0.0000, P06=0.3839, P07=0.0007, P08=1.0000, P08_processing_duration=0.0005, P09=10.5328, P10=7.7781, P11=8.3096, P12=174.0157, P12_agent_process=205.6747, P12_ppocr_worker_process=174.0157 | 1 |
| cavebots | Delayed `53dd46b110b14676bf8fec3f00ec649e`: 10.415s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0082, P03=0.0423, P04=0.0003, P06=0.4898, P07=0.3722, P08=3.0000, P08_processing_duration=0.0009, P09=10.4155, P12=171.8413, P12_agent_process=103.7388, P12_ppocr_worker_process=171.8413 | 1 |
| cavebots | Delayed `1c5b0d34d0b4406baba8b0a5e722671a`: 10.134s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0053, P03=0.1285, P04=0.0003, P05=0.0000, P06=0.4714, P07=0.0051, P08=3.0000, P08_processing_duration=0.0013, P09=10.1341, P10=7.7529, P11=7.8814, P12=175.0030, P12_agent_process=103.2005, P12_ppocr_worker_process=175.0030 | 1 |
| cavebots | Delayed `48558fc9a26048bc97556fb95cf85c33`: 10.087s vs 10.000s | N/A | N/A | P01=0.0352, P02=0.0053, P03=0.0410, P04=0.0018, P05=0.0000, P06=0.5124, P07=0.0456, P08=2.0000, P08_processing_duration=0.0007, P09=10.0872, P10=7.8664, P11=7.9074, P12=168.5716, P12_agent_process=117.8685, P12_ppocr_worker_process=168.5716 | 1 |
| cavebots | Delayed `3c24fbd54d624758b934cb3c89850951`: 10.055s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0032, P03=0.0336, P04=0.0003, P05=0.0000, P06=0.4913, P07=0.0208, P08=2.0000, P08_processing_duration=0.0009, P09=10.0548, P10=7.3680, P11=7.4016, P12=178.7867, P12_agent_process=104.7100, P12_ppocr_worker_process=178.7867 | 1 |
| cavebots | Delayed `b99f9f96391244a39d79b7909458acff`: 10.037s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0034, P03=0.0354, P04=0.0013, P05=0.0000, P06=0.1251, P07=0.0011, P08=2.0000, P08_processing_duration=0.0005, P09=10.0373, P10=7.5786, P11=7.6140, P12=164.3584, P12_agent_process=150.8459, P12_ppocr_worker_process=164.3584 | 1 |
| cavebots | Delayed `40c28348c78b4f4aa1ebb995a5bf2a72`: 10.037s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0049, P03=0.0355, P04=0.0012, P05=0.0000, P06=0.4714, P07=0.0012, P08=2.0000, P08_processing_duration=0.0007, P09=10.0371, P10=9.1822, P11=9.2177, P12=177.9081, P12_agent_process=178.3860, P12_ppocr_worker_process=177.9081 | 1 |
| cavebots | Delayed `4e7c4d00e22b4a9a96adb34138b037bc`: 10.035s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0029, P03=0.0335, P04=0.0003, P05=0.0000, P06=0.4821, P07=0.0005, P08=1.0000, P08_processing_duration=0.0009, P09=10.0347, P10=7.4533, P11=7.4869, P12=168.2089, P12_agent_process=176.8354, P12_ppocr_worker_process=168.2089 | 1 |
| cavebots | Delayed `cd9e56127b55413f966104da0b2487e2`: 10.034s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0047, P03=0.0328, P04=0.0002, P05=0.0000, P06=0.1160, P07=0.0008, P08=1.0000, P08_processing_duration=0.0003, P09=10.0340, P10=7.9594, P11=7.9922, P12=178.5837, P12_agent_process=101.0836, P12_ppocr_worker_process=178.5837 | 1 |
| cavebots | Delayed `1d4ef8b8034846a4b35075e35e8bc4ff`: 10.034s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0051, P03=0.0324, P04=0.0003, P05=0.0000, P06=0.1066, P07=0.0009, P08=2.0000, P08_processing_duration=0.0004, P09=10.0339, P10=7.5224, P11=7.5548, P12=177.5024, P12_agent_process=156.9001, P12_ppocr_worker_process=177.5024 | 1 |
| cavebots | Delayed `307913ab9f414157bfb08cdd768b16d3`: 10.032s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0031, P03=0.0303, P04=0.0006, P05=0.0000, P06=0.1170, P07=0.0009, P08=2.0000, P08_processing_duration=0.0005, P09=10.0317, P10=9.2778, P11=9.3081, P12=156.2346, P12_agent_process=103.7654, P12_ppocr_worker_process=156.2346 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0006 | 0.0006 | 16 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0003 | 0.0003 | 16 |
| off_line | Scheduled to inference submission (P03) | 0.0009 | 0.0013 | 0.0013 | 16 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0001 | 0.0004 | 390 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 4 |
| off_line | Gameplay callback duration (P06) | 0.0891 | 0.2087 | 0.3020 | 390 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0000 | 0.0000 | 16 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 390 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0006 | 0.0058 | 390 |
| off_line | Strategic request interval (P09) | 5.8041 | 10.0313 | 10.0313 | 15 |
| off_line | Strategic inference duration (P10) | 2.0450 | 2.2273 | 2.2273 | 16 |
| off_line | Total strategic request duration (P11) | 2.0457 | 2.2282 | 2.2282 | 16 |
| off_line | Agent/OCR worker CPU utilization (P12) | 130.0971 | 223.1800 | 280.6319 | 762 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.2889 | 136.3459 | 154.0510 | 390 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 179.1954 | 238.0692 | 280.6319 | 372 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `6112a46999bc4315883d76f2197ece91`: 10.031s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0002, P03=0.0006, P04=0.0000, P06=0.1750, P07=0.0000, P08=2.0000, P08_processing_duration=0.0001, P09=10.0313, P10=2.0568, P11=2.0574, P12=119.1636, P12_agent_process=101.1161, P12_ppocr_worker_process=119.1636 | 1 |
| off_line | Delayed `cb7a801b19b84858a2ead879dc8de762`: 10.009s vs 10.000s | N/A | N/A | P01=0.0004, P02=0.0002, P03=0.0010, P04=0.0000, P06=0.0662, P07=0.0000, P08=2.0000, P08_processing_duration=0.0002, P09=10.0087, P10=2.1038, P11=2.1048, P12=129.8303, P12_agent_process=101.2429, P12_ppocr_worker_process=129.8303 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2423 | 0 | 2423 | 0 |
| blarglike | 2391 | 0 | 2391 | 0 |
| cavebots | 1451 | 0 | 1451 | 0 |
| off_line | 1628 | 0 | 1628 | 0 |
