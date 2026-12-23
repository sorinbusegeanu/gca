# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $660 (normalized 0.1146) by 67.6s, then remained flat through the end. The run lost all eight lives and ended at the menu; the trace cannot attribute specific score gains or losses to actions because objective-correlated changes and assessed outcomes are absent. Repeated stationary fire and late, long unverified actions left little useful adaptation. [Observed]
Evidence: health-step-216, stop-final, gga-1:asteroid_capitalist:160, gga-1:asteroid_capitalist:1352, gga-1:asteroid_capitalist:1636

#### Recovery

One start was confirmed, averaging 7.26s; no restart occurred. A later strategic response correctly recognized the $660 end screen and proposed restarting, but its click/play and follow-on firing were not confirmed within the trace. [Uncertain] Whether the late click actually started a new run is unknown; the final screenshot still shows the result/menu screen.
Evidence: 6fbf05688120422aa2c92ff596d2d554, gga-1:asteroid_capitalist:1636, 789be2bfddb448cda7c2073c45d74edc, gga-1:asteroid_capitalist:1988

#### Execution

Confirmed firing/aiming actions and movement-plus-fire were physically executed; early repeated ArrowDown+A and S+fire patterns provided little varied control, while the score later rose during sustained firing. That is correlation only, not proof those actions caused the gains. Three scripts (aim_and_fire, fly_down_fire, fly_up_fire) were rejected at validation; execution failures were zero. One long fly-and-shoot action was pending/unconfirmed, and strategic actions often ran substantially shorter than requested. [Observed] Action effectiveness per execution is unassessed.
Evidence: script_execution, input_activity, e2b473e5fd08494d8a55d049e33ac48d, c569da67fbca48ff946370188f0fcc8e, 789be2bfddb448cda7c2073c45d74edc

#### Strategic LLM

Strategic advice repeated the useful core loop—aim toward enemy clusters and fire—but often relied on stale spatial descriptions and unsupported hit-rate assumptions. The recommendation to aim-left/fire was followed by score growth, but no execution-level attribution is available. Responses were slow (mean 6.69s, p95 9.01s); 12 requests produced 11 responses and one unanswered request. Several late recommendations arrived after the game had ended, limiting contribution.
Evidence: 075d4dc473e34247a73b311193a39531, 84d6b2214776486bb3f05b8deac06063, 59780abbfb3f405090c2e4f97e489d65, 8711af8054ca42b8b79412cbfcc7bb01, strategic_llm

#### OCR

No OCR-recognized failure messages or strategic classifications were recorded. No significant failure message can be reported from the trace; this is an evidence-coverage limitation, not proof none appeared.
Evidence: gameplay_failure_metrics

#### Memory

Memory retained relevant mechanics, scoring, lives, and some enemy/player positions, but later location descriptions conflicted as the scene changed. It also repeated the aim-and-fire strategy without incorporating reliable action outcomes; the final restart plan was sensible but too late to verify.
Evidence: strategic_memory, 59780abbfb3f405090c2e4f97e489d65, 8711af8054ca42b8b79412cbfcc7bb01

#### Prioritized recommendations

1. Use short aim-and-fire bursts aimed at currently observed enemy clusters; re-observe and adjust direction after each burst rather than holding one aim for tens of seconds. This targets the long score plateau while avoiding causal overclaim. (evidence: health-step-216, health-step-331, input_activity, c3853d41ad4248bdb0b2e9783eb10c22)
2. Pair firing with deliberate movement/evasion and verify remaining lives after each brief action; the run ended with all lives lost. Exact safest movement pattern is unknown from this trace. (evidence: gga-1:asteroid_capitalist:160, gga-1:asteroid_capitalist:1352, gga-1:asteroid_capitalist:1636)
3. Reduce strategic latency and keep spatial advice tied to the freshest screenshot; avoid continuing an old aim plan after the score stops changing or the menu appears. (evidence: strategic_llm, recommendation_freshness_metrics, 59780abbfb3f405090c2e4f97e489d65, 8711af8054ca42b8b79412cbfcc7bb01)
4. On detecting the results/menu screen, click Play promptly and confirm gameplay has resumed before spending the remaining episode time on combat actions. (evidence: gga-1:asteroid_capitalist:1636, start_restart_metrics, 789be2bfddb448cda7c2073c45d74edc)
5. Add score/life before-and-after outcome checks for each execution; current coverage has no assessed outcomes or objective-correlated change counts, so effective versus ineffective patterns cannot be established reliably. (evidence: gameplay_outcome_metrics, objective_indicator_metrics)

### blarglike

**Status:** complete

#### Gameplay

Very low result: raw score 2 (normalized 0.00111). Score stayed 1 through most of the run, rose to 2 around 62.6 s, then remained there; the player never got beyond Floor 1. Movement used many repeated directional actions and paired directions, with frequent reversals, while the battery steadily fell. The trace does not support classifying individual moves as effective/ineffective: gameplay outcome assessment is 0/104, with no score/resource deltas correlated to individual executions. Objective metrics do show 9 positive and 77 negative Battery changes, but do not establish which actions collected pickups or caused progress. [Uncertainty: screenshot-only pixel changes are not enough to attribute causality.]
Evidence: benchmark_score, score_progression, gameplay_outcome_metrics, objective_indicator_metrics, input_activity, executions, representative_screenshots

#### Recovery

Start and restart were both confirmed; start averaged 2.29 s and restart 7.97 s, so restart was notably slower. The game explicitly said to press R to restart. A later R input was physically confirmed, but lifecycle metrics record only one restart opportunity; the subsequent run still ended at score 2, so repeat-start success/effectiveness is uncertain.
Evidence: start_restart_metrics, game_context, executions, score_progression

#### Execution

Physical delivery was generally reliable: 103/104 eligible executions were confirmed, with 103 completed steps and one unverified pending action; there were no execution failures. However, 4 script validations failed, rejecting the four `move_*` scripts, while only 4 of 44 proposed scripts were registered. Inputs often combined two directions despite the stated one-grid-step-per-press controls, and long repeated directional sequences were not checked against outcomes. Those are execution-quality risks, not proven causes of the low score.
Evidence: script_execution, script_changes, game_context, input_activity, executions

#### Strategic LLM

The strategic model correctly identified the score formula, battery cost, pickups, and need to reach stairs. But its advice was inconsistently grounded and stale: it repeatedly proposed collecting then descending despite battery loss, sometimes mislocated stairs/items, and late recommendations repeated `move_right` from an observation at 81.6 s while battery was critically low. Strategic responses were slow (15 responses, mean 6.83 s; P09 median 10.06 s), and requests were sometimes repeated for the same direction. The trace does not establish that recommendations caused any particular movement outcome.
Evidence: strategic_memory, strategic_requests, strategic_llm, strategic_performance_metrics, score_progression

#### OCR

No OCR-recognized messages or detected failure messages are recorded in the OCR metrics. The supplied game context and strategic findings do report the terminal text `== MISSION SUCCESS == Press 'R' to restart! ==`, but this run provides no OCR evidence for it. No other failure message is established.
Evidence: gameplay_failure_metrics, current_state_metrics, game_context, strategic_memory

#### Memory

Useful retained strategic memory included mechanics (score = floor × nutrients; every move costs battery, including wall bumps), resource meanings, and the need to reach stairs. It also preserved occasional battery/nutrient/score snapshots. Retention quality was mixed: later findings repeated stale or contradictory positions and guesses about stairs, and the recorded execution history was not enough to turn recommendations into verified action outcomes. Persistent cross-run retention cannot be determined from this single episode.
Evidence: strategic_memory, current_state_metrics, representative_screenshots, gameplay_outcome_metrics

#### Prioritized recommendations

1. Use a closed-loop route planner: after each single directional press, refresh position, battery, nutrients, and stairs location; stop or replan when the observed state contradicts the route. Prioritize enough battery pickups to safely reach stairs, then descend rather than spending moves on unverified exploration. (evidence: game_context, strategic_memory, objective_indicator_metrics, score_progression, gameplay_outcome_metrics)
2. Repair and validate the directional script interface, then use one key per press and verify the resulting grid/state before continuing. Avoid simultaneous direction keys and repeated long runs without state checks. (evidence: script_execution, script_changes, game_context, input_activity)
3. Make strategic requests faster and state-fresh; do not reuse old coordinates or repeat a direction from a stale screenshot, especially at low battery. Prefer concise route instructions with explicit battery budget and a fallback to the nearest battery/stairs. (evidence: strategic_requests, strategic_memory, strategic_performance_metrics)
4. Shorten and verify restart handling: after the terminal prompt, send R promptly and confirm the new active-game state before issuing movement. The observed restart took substantially longer than initial start. (evidence: start_restart_metrics, game_context, executions)
5. Capture correlated before/after state or screenshots for each action so pickup collection, wasted bumps, route progress, and effective/ineffective patterns can be measured rather than inferred from pixel changes. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, input_activity)

### cavebots

**Status:** complete

#### Gameplay

Raw score was 99/600 (normalized 0.165); the run never shows a win. Play opened at the start, but gameplay mostly dug around the Core and did not establish a visible defensive/economic plan. Metrics classify no action outcomes, so effectiveness cannot be fully verified. Screenshots show resource gains and expanding tunnels, but not a confirmed score benefit from individual actions.
Evidence: score_progression, game_context, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:4, gga-1:cavebots:1984

#### Recovery

No restart or post-defeat recovery was recorded (start/restart metrics are zero). Since the trace ends at 99 seconds with no detected failure message, whether a defeat/restart opportunity occurred is unknown; start/restart effectiveness cannot be assessed.
Evidence: start_restart_metrics, gameplay_failure_metrics, score_progression

#### Execution

Trace reports 15 rejected scripts and zero script execution failures; 74 verified steps completed, with 63 eligible executions but zero assessed outcomes. Repeated digging at fixed coordinates and prolonged edge scrolling are prominent patterns; repeated attempts after little or no visual response suggest poor feedback-driven adaptation, but pixel changes alone do not prove actions ineffective. Some digging did coincide with resource increases (Stone 0→1, later 4→7; Iron 0→3), while generator attempts have no recorded resource/score confirmation.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:592, gga-1:cavebots:1096, gga-1:cavebots:1984

#### Strategic LLM

Strategic calls were valid, with 11 responses from 12 requests, mean latency 7.70 s (p95 9.28 s). Advice correctly identified the score condition, digging adjacency, and the indestructible east boundary; however, it repeatedly proposed digging into that boundary and did not convert the resource/economy/defense objective into verified generator, turret, or factory progress. Recommendation usefulness is therefore mixed; causal contribution to score is unmeasured. Several actions used stale source observations and some referenced unavailable screenshots.
Evidence: strategic_llm, strategic_requests, strategic_memory, script_changes, gga-1:cavebots:1360, gga-1:cavebots:1664

#### OCR

No OCR-recognized failure messages or strategically classified failures were recorded. Visual context includes “Unreachable block” and “Outer block (indestructible)” at supplied frames; the latter is a strong constraint that should stop repeated eastward digging. No explicit defeat/restart prompt is evidenced.
Evidence: gameplay_failure_metrics, gga-1:cavebots:320, gga-1:cavebots:1360, gga-1:cavebots:1984

#### Memory

Useful retained knowledge included core/tunnel location, adjacency rules, resource state, and the indestructible boundary. But later advice contradicted this retained boundary warning by continuing eastward digging, and persistent findings were truncated/incomplete in the supplied records. Memory retention is evident; consistent use is weak. Whether any memory directly improved score is unknown.
Evidence: strategic_memory, current_findings, gga-1:cavebots:1360, gga-1:cavebots:1664

#### Prioritized recommendations

1. Use screenshot-grounded state checks to avoid known indestructible/unreachable cells; after a failed dig or no clear progress, re-localize and choose an adjacent valid target rather than replaying the same coordinate. (evidence: script_changes, input_activity, gga-1:cavebots:320, gga-1:cavebots:1360)
2. Prioritize a confirmed economy-to-defense sequence: exploit reachable resource blocks, build/verify generators, then build turrets or factories against the eastern mutants. Do not count a click-plus-Q sequence as a successful build without state/resource confirmation. (evidence: game_context, objective_indicator_metrics, strategic_memory, gga-1:cavebots:1096, gga-1:cavebots:1664)
3. Make strategic memory actionable and fresh: carry forward the indestructible-wall warning, reconcile contradictory map interpretations, and avoid repeating long scripts from stale frames; strategic latency is substantial relative to the short run. (evidence: strategic_llm, strategic_requests, strategic_memory, input_activity)
4. Improve outcome instrumentation and restart handling: capture score/health/resource deltas and before/after frames, classify failure prompts, and confirm PLAY/OK transitions so future runs can distinguish productive actions and recover after defeat. (evidence: gameplay_outcome_metrics, start_restart_metrics, gameplay_failure_metrics, execution)

### off_line

**Status:** complete

#### Gameplay

Very poor outcome: normalized score 0.0487 (best observed 38; final raw score 4). Score repeatedly reset after brief gains (e.g., 26→3 near 19 s, 38→2 near 57 s, 33→7 near 83 s), consistent with repeated deaths; exact causes are unverified. The game explicitly rewards staying on the green line, collecting blue healing squares, and avoiding orange squares. Screenshots show the player centered on the line early, but later menu states and score/high-score display; pixels alone do not establish what caused each reset.
Evidence: score_progression, benchmark_score, gga-1:off_line:384, gga-1:off_line:1192, gga-1:off_line:1712, gga-1:off_line:1984

#### Recovery

Initial start was quick (0.86 s). Thirteen restart opportunities were confirmed, averaging 3.22 s; one final restart was started but unconfirmed. Restarts did resume scoring in several cycles, but repeated deaths/resets and restart delays consumed much of the 100 s episode. Start/restart execution itself was mostly physically confirmed; the unconfirmed final attempt has no after-observation.
Evidence: start_restart_metrics, 4e536f5e88a34d73898137617ebfd682, d7c3ffaa5ed048c98dc1c69fb51224b4, fc72f7d4f43b44d9878152b4faf84bbd

#### Execution

Execution reliability was high: 198 completed verified steps, 0 validation or execution failures, and 1 unverified step. Actions were mostly short 200 ms directional inputs, including single directions and diagonals; however, no action has scored/health outcome attribution, so effective versus ineffective individual patterns cannot be established. Long repeated runs of the same direction warrant visual checks, not a causal verdict. Idle intervals also occurred, with results unknown.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, score_progression

#### Strategic LLM

17 requests yielded only 4 responses; 16 were terminal and 1 unanswered, with mean response latency about 2.09 s. No findings or correlated recommendations/executions are supplied, so recommendation quality and contribution to score are unknown. P09 latency reached 10.06 s, potentially costly in a short-lived control loop, though its direct gameplay effect is not measured.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics

#### OCR

No OCR-recognized or detected failure messages, and no current-state failure records. The supplied game instructions are consequential: stay on the green line to preserve health, collect blue squares to increase health, avoid orange squares because health drains quickly, use arrow keys, and press Space to start/restart. Failure messages are therefore unavailable, not evidence that no failures occurred.
Evidence: game_context, gameplay_failure_metrics, current_state_metrics, gga-1:off_line:4

#### Memory

No strategic memory entries were supplied; retained/useful memory cannot be assessed. The game instructions in the initial screen are useful guidance, but there is no evidence they were encoded or reused as persistent memory.
Evidence: strategic_memory, gga-1:off_line:4

#### Prioritized recommendations

1. Prioritize closed-loop survival control: read player position relative to the green line and nearby orange/blue squares, then make short corrective steering inputs and verify health/score before repeating. Avoid committing to repeated fixed-direction chunks without checking state; expected score benefit is high given frequent score resets, but exact death causes remain unverified. (evidence: score_progression, input_activity, gameplay_outcome_metrics, gga-1:off_line:384)
2. Treat each score reset/menu appearance as a recovery boundary: promptly issue Space, confirm gameplay resumed, and avoid restarting without checking whether the game is already active. Reduce the observed restart delay from 3.22 s average where possible. (evidence: start_restart_metrics, score_progression, gga-1:off_line:1192)
3. Improve evidence instrumentation so action outcomes can be classified: capture score/health and before-after state around executions, and correlate strategic requests with executed actions. This is necessary to distinguish effective from ineffective directional patterns rather than infer from pixels. (evidence: gameplay_outcome_metrics, recommendation_freshness_metrics, strategic_llm)
4. Reduce strategic-loop latency or rely on a responsive visual/CPU controller for immediate steering; only 4 of 17 requests returned responses and P09 p95 was 10.06 s. The score benefit is plausible but unproven without correlated response/action evidence. (evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Gameplay outcome attribution is effectively absent across all four games: per-action score/resource/health deltas are unclassified, and benchmark coverage reports zero pixel/score/health/resource changes. This blocks reliable action learning and makes screenshot-only causal conclusions unsafe. [gameplay_outcome_metrics; objective_indicator_metrics; measurement_coverage]
- Strategic loop is poorly matched to real-time play: responses take roughly 2–8 s on average, often much longer at P09, and some requests are unanswered or do not yield usable findings. [strategic_performance_metrics; strategic_llm]
- Run recovery and terminal-state handling are inconsistent: one game has repeated resets, others lack recovery verification, and late or unconfirmed restart actions waste episode time. [start_restart_metrics; score_progression; executions]

### Game-specific problems

- Asteroid Capitalist: score plateaued at 660 by 67.6 s (normalized 0.1146), then stayed flat; all eight lives were lost. Fixed/long aim-fire patterns were not reliably adapted, and the proposed late restart was not confirmed. [health-step-216; health-step-331; gga-1:asteroid_capitalist:1636; 789be2bfddb448cda7c2073c45d74edc]
- Blarglike: only reached Floor 1 and raw score 2 (normalized 0.00111). Movement was repetitive, battery-costly, and often combined directions despite single-press controls; only 4/44 proposed scripts registered. [benchmark_score; game_context; script_changes; objective_indicator_metrics]
- Cavebots: raw score 99/600 (normalized 0.165), with no win evidence. Digging repeated around fixed coordinates and sometimes toward a known indestructible boundary; no verified economy-to-defense progression followed resource gathering. [score_progression; gga-1:cavebots:1360; strategic_memory; objective_indicator_metrics]
- Off Line: final raw score 4 despite peaks of 26–38, with repeated score resets consistent with deaths but not causally established. Thirteen restarts consumed time; only 4/17 strategic requests returned responses. [score_progression; benchmark_score; start_restart_metrics; strategic_llm]

### Transferable gameplay knowledge

- Use a fast, closed-loop controller: take a short action, inspect current state, then replan. Long fixed-direction or fixed-aim sequences are a poor default when state changes and individual effects are unmeasured. [input_activity; score_progression; gameplay_outcome_metrics]
- Keep game-specific mechanics in explicit state: Blarglike moves consume battery and score depends on floor/nutrients; Off Line rewards staying on the green line, collecting blue squares, and avoiding orange squares; Cavebots has adjacency constraints and an indestructible boundary. [game_context; strategic_memory; gga-1:cavebots:1360]
- Confirm transitions before continuing: verify start/restart actually reaches active play, and verify build/resource actions before treating them as successful. [start_restart_metrics; script_execution; objective_indicator_metrics]

### Script consolidation decisions

- Consolidate Blarglike to four validated single-direction scripts; reject simultaneous-direction variants unless separately shown necessary and state-verified. [script_changes; game_context]
- For Cavebots, replace coordinate-name proliferation with a small parameterized adjacent-target dig action plus explicit boundary checks; keep build actions separate and require post-action resource/structure confirmation. [script_changes; gga-1:cavebots:1360; objective_indicator_metrics]
- For Asteroid Capitalist, retain short aim/fire and movement/fire primitives, but remove unvalidated variants and long unconfirmed composites; parameterize aim from the latest observation. [script_execution; script_changes; 789be2bfddb448cda7c2073c45d74edc]
- For Off Line, no game-specific scripts were proposed; consolidate the repeated generic arrows/diagonals and start/restart keys into a small directional controller with explicit state checks rather than preserving near-duplicate scripts. [script_execution; start_restart_metrics]

### Prioritized recommendations

- P1: Fix outcome instrumentation first: correlate every action with before/after score, health, resources, position, and transition state; distinguish physical execution from gameplay effect. This is the shared blocker to evidence-based score optimization. [gameplay_outcome_metrics; objective_indicator_metrics; measurement_coverage]
- P2: Deploy short-horizon closed-loop gameplay with current-state refresh and game-specific constraints. Highest targets: Blarglike battery-budgeted route to stairs; Off Line line-following/obstacle avoidance; Asteroid aim-and-fire retargeting; Cavebots valid digging followed by verified economy/defense. [game_context; strategic_memory; score_progression; gga-1:cavebots:1360]
- P3: Reduce strategic dependence/latency in time-sensitive control; reserve slow strategic calls for route/plan selection and use fast visual/CPU actions for steering, targeting, and immediate replanning. [strategic_performance_metrics; strategic_llm]
- P4: Add robust terminal detection and restart confirmation; avoid restarting active runs, and avoid late unverified recovery attempts. This is especially valuable for Off Line’s repeated resets and Asteroid’s missed end-screen recovery. [start_restart_metrics; score_progression; gga-1:asteroid_capitalist:1636]

## Deterministic evidence and metrics

## asteroid_capitalist — v3316-20261223_021303-gcastarter_r01_01_asteroid_capitalist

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

- Average findings length: 80.3 words across 10 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3316-20261223_021303-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 86 change(s) across Battery: 9 increased and 77 decreased; maximum values changed in 2 reading(s); 86 change(s) overlap verified script executions. Progress attribution: 0 passive, 79 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 84.8 words across 14 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3316-20261223_021303-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 14 change(s) across Energy, Iron: 9 increased and 5 decreased; maximum values changed in 0 reading(s); 13 change(s) overlap verified script executions. Progress attribution: 1 passive, 10 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 96.9 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3316-20261223_021303-gcastarter_r01_04_off_line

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
| asteroid_capitalist | 7.26s | N/A | 7.26s | 1 | 0 |
| blarglike | 2.29s | 7.97s | 5.13s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.86s | 3.22s | 3.05s | 14 | 1 |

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
| asteroid_capitalist | 31/32 (96.9%) | 0/32 (0.0%) | 0/32 (0.0%) | 0/32 (0.0%) | 0/32 (0.0%) | 27/32 (84.4%) |
| blarglike | 103/104 (99.0%) | 0/104 (0.0%) | 0/104 (0.0%) | 0/104 (0.0%) | 0/104 (0.0%) | 43/104 (41.3%) |
| cavebots | 62/63 (98.4%) | 0/63 (0.0%) | 0/63 (0.0%) | 0/63 (0.0%) | 0/63 (0.0%) | 29/63 (46.0%) |
| off_line | 198/198 (100.0%) | 0/198 (0.0%) | 0/198 (0.0%) | 0/198 (0.0%) | 0/198 (0.0%) | 194/198 (98.0%) |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0332 | 10.3375 | 10.3375 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0631 | 10.5736 | 10.5736 | 15 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0435 | 10.5001 | 10.5001 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 6.1722 | 10.0628 | 10.0628 | 16 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
