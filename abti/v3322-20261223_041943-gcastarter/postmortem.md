# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $440 by 68s, then the menu returned; restart yielded only $50 by 100s (normalized score 0.0764). The main run accumulated kills but lost all lives; the second run underperformed. Outcomes are not comprehensively attributable per action: 0/77 executions assessed, and no health/resource change coverage. Repeated fixed-point firing dominated, with limited adaptation despite changing enemy positions and a long zero-score stretch after restart.
Evidence: gga-1:asteroid_capitalist:504, gga-1:asteroid_capitalist:692, gga-1:asteroid_capitalist:1296, gga-1:asteroid_capitalist:1396, gga-1:asteroid_capitalist:1948, gga-1:asteroid_capitalist:1984

#### Recovery

One start and one restart were both confirmed. Start took 6.26s and restart 1.86s; the menu was visible again after the first run, and the second run resumed. Restarting was effective operationally but did not recover the earlier score: the second run ended at $50. No explicit failure messages were detected. The menu instructions state click Play; movement uses WASD/arrows, mouse aims, and left mouse fires.
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1396, gga-1:asteroid_capitalist:1984

#### Execution

Confirmed firing while holding S at screen center was a productive pattern during parts of the first run: score rose from $30 at 26s to $440 at 68s amid repeated fire-key actions. However, identical center firing later produced mostly flat score, and after restart score stayed zero through 92s before reaching $50. Several movement-only or brief click patterns have no evidenced score gain. Strategic scripts were often pending/unconfirmed or truncated (requested 2s but actual 0.2–0.6s); five script-validation failures were rejected. Do not label individual actions effective/ineffective from pixel changes alone; deterministic action-level assessment is absent.
Evidence: gga-1:asteroid_capitalist:504, gga-1:asteroid_capitalist:692, gga-1:asteroid_capitalist:1024, gga-1:asteroid_capitalist:1296, gga-1:asteroid_capitalist:1396, gga-1:asteroid_capitalist:1948

#### Strategic LLM

Recommendations had some useful direction—aim at enemy clusters and fire, and combine movement with firing—but were frequently spatially uncertain and stale by execution (median source-to-execution 9.39s; four spatial recommendations marked uncertain). Several findings contradicted current score/lives, including reporting score zero when score was already accumulating. One request failed with HTTP 502, one was unanswered, and 8/11 responses arrived; mean latency was about 7s. Likely contribution to score is unproven because strategic outcomes are unassessed and requests lagged gameplay.
Evidence: gga-1:asteroid_capitalist:224, gga-1:asteroid_capitalist:400, gga-1:asteroid_capitalist:756, gga-1:asteroid_capitalist:1576

#### OCR

OCR captured useful menu text and some score/lives readings, but gameplay OCR was noisy: many low-confidence symbols and misread score values. Metrics show 2,658 OCR regions and zero strategically classified messages; no failure messages or target coordinates were detected. Prefer structured score records over raw OCR for progress judgments.
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1376, gga-1:asteroid_capitalist:1996

#### Memory

Retained memory contained useful controls, objective, and an early enemy-position hypothesis, but accumulated stale or contradictory state: it claimed zero score after prior score gains and inaccurate lives/player positions. Execution history was supplied, yet the strategy did not reliably update from the score trajectory. Retain stable mechanics and validated action results; timestamp or discard transient spatial/score claims unless refreshed from current evidence.
Evidence: gga-1:asteroid_capitalist:224, gga-1:asteroid_capitalist:400, gga-1:asteroid_capitalist:756, gga-1:asteroid_capitalist:1576

#### Prioritized recommendations

1. Replace long open-loop center-fire repeats with short, confirmed aim/fire bursts against currently observed enemy clusters; re-read score after each burst and change aim when score stalls. Preserve the first-run productive firing pattern, but verify per-action outcomes before attributing kills. (evidence: gga-1:asteroid_capitalist:504, gga-1:asteroid_capitalist:692, gga-1:asteroid_capitalist:1296, gga-1:asteroid_capitalist:1948)
2. Improve survival by combining firing with deliberate movement and using current life indicators to trigger repositioning; first run ended at the menu after reaching $440, while the second had a much lower result. Exact cause of the life loss is unknown. (evidence: gga-1:asteroid_capitalist:1296, gga-1:asteroid_capitalist:1396, gga-1:asteroid_capitalist:1984)
3. Reduce strategic latency and reject stale spatial advice: refresh screenshots/state at decision time, cap recommendation age, and favor executable short actions. The roughly 9.4s source-to-execution delay is material in this moving-target game. (evidence: gga-1:asteroid_capitalist:224, gga-1:asteroid_capitalist:1576)
4. Fix script validation and execution confirmation so requested durations are honored or surfaced as partial; pending 2s actions frequently ran only 0.2–0.6s, limiting confidence and likely useful action time. (evidence: gga-1:asteroid_capitalist:932, gga-1:asteroid_capitalist:1112, gga-1:asteroid_capitalist:1576)
5. Use trace score/lifecycle signals as the source of truth and avoid treating noisy OCR or visual change as proof of action effectiveness; add per-action score and survival outcome attribution. (evidence: gga-1:asteroid_capitalist:504, gga-1:asteroid_capitalist:1396, gga-1:asteroid_capitalist:1996)

### blarglike

**Status:** complete

#### Gameplay

Score stayed at 1 (normalized 0) on Floor 1 with one nutrient; the run did not descend. Most later actions were repeated rightward moves despite no demonstrated score/resource gain. Outcome labels are unavailable (0/89 assessed), so individual movement effectiveness is uncertain. Battery is the objective resource and movement cost; tracked changes were mostly negative (73), with no maximum-change events.
Evidence: gga-1:blarglike:1988, gga-1:blarglike:1292, gga-1:blarglike:1744, gga-1:blarglike:1996

#### Recovery

Start and restart both completed and were confirmed. Start averaged 1.40 s; restart averaged 14.22 s, so restart was notably slow. The restart occurred after the first battery depletion; the second run then continued but did not improve the final score. The trace does not establish why restart took so long.
Evidence: ee235050abfd4a4c921d0e700b531286, 19d0f3eec80b45629c7a988c10ea451f, gga-1:blarglike:664, gga-1:blarglike:1988

#### Execution

Inputs were generally physically completed (100 completed, no partial/mismatch/failed steps); however, 4 movement scripts were rejected at validation. Repeated right moves dominated long stretches, and battery sometimes fell sharply (e.g. 50→43 on a left execution; 32→28 on a diagonal input). Since wall bumps also cost battery and position outcomes were not systematically assessed, wasteful bumping is plausible but not proven. Some multi-key diagonal requests are contrary to one-step directional control and should be avoided unless verified.
Evidence: move_left, move_right, move_down, move_up, 590b9b47d1ed40d8a9a081c85220e260, 724561f5f152468595161f02193eb6d2, gga-1:blarglike:1988

#### Strategic LLM

Strategic guidance correctly identified the score objective, battery cost, and need to collect nutrients and descend, but its contribution appears weak: responses took about 6 s on average, 13 requests were delayed, recommendations often repeated all four directions rather than selecting a route, and execution lag from source averaged 11.05 s. Advice also misread positions/resources and persisted across many moves; it did not yield a floor transition or score increase. These data support poor operational usefulness, though exact causal contribution is unmeasured.
Evidence: c7e5f650d1964188b7f035ba5f279859, cc0c5b4f6a9c467fa4bebfd020e3b5fe, 05a9c2ad4a2847ee9c05f63ba0b22815, d7d87801ee8d4e349a2fc39270695e90

#### OCR

No failure messages were detected in structured failure metrics. OCR saw noisy snippets such as “Ooof” and HUD text, but 2,403 recognized regions were awaiting strategic classification; they should not be treated as confirmed game instructions or errors. The game-provided instructions are clear: arrow keys move one grid step, animation-time presses are ignored, every move including wall bumps costs battery, and R restarts after battery depletion.
Evidence: gga-1:blarglike:1412, gga-1:blarglike:1912, gga-1:blarglike:1988, gga-1:blarglike:664

#### Memory

Useful retained memory included the mechanics, score formula, battery constraint, and goal of collecting nutrients then descending. But state estimates became inconsistent (including implausible score/nutrient interpretations), and stale findings were reused while movement continued. Memory retention is evident; its accuracy and usefulness were mixed. No reliable trace shows strategic memory producing a successful route.
Evidence: c7e5f650d1964188b7f035ba5f279859, e05396119e8f47288f2452d69223010d, 87642109e20943c8aced4d5307976e6a, gga-1:blarglike:1988

#### Prioritized recommendations

1. Replace open-loop directional repetition with a fresh-map, closed-loop route: identify player, flowers, batteries, and stairs; choose a reachable target; issue one step, then re-observe and update position/resources. Stop immediately when a move fails to advance or battery drops unexpectedly. This most directly addresses the unchanged score and repeated movement. (evidence: gga-1:blarglike:1744, gga-1:blarglike:1988, gga-1:blarglike:1292)
2. Prioritize a feasible nutrient-and-stairs route under a battery budget; avoid optional detours and wall bumps, and verify pickups from HUD changes before continuing. The score is floor × nutrients, so merely surviving on Floor 1 does not improve it. (evidence: gga-1:blarglike:264, gga-1:blarglike:444, gga-1:blarglike:1988)
3. Make strategic requests actionable and time-bounded: return a single next move or short verified sequence, refresh context after meaningful state changes, and discard stale direction sets. Reduce strategic latency so recommendations are not executed several seconds after their source state. (evidence: c7e5f650d1964188b7f035ba5f279859, 73100d8da4814ee58303c7d1d7144c6d, d9d2004909244341953aa5a104beb3a8)
4. Improve restart handling and subsequent-run planning: confirm the restart promptly, then use a new state/map rather than replaying generic movement. Restart succeeded, but took 14.22 s and the restarted run still ended at score 1. (evidence: 19d0f3eec80b45629c7a988c10ea451f, gga-1:blarglike:1988)
5. Validate directional scripts and prohibit simultaneous perpendicular keys unless the game’s behavior is established; preserve the reliable one-key, one-step control pattern. (evidence: move_up, move_down, move_left, move_right, 724561f5f152468595161f02193eb6d2)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 seconds (normalized 0.165), far below the 600-second cap. The run spent most of its 100 seconds probing/digging around the Core rather than building generators, turrets, or bot factories; Iron remained 0 and Stone only reached 3. These missing build steps are the clearest gameplay gap, though the trace does not establish what exact build prerequisites were met. [gga-1:cavebots:1996]
Evidence: gga-1:cavebots:1996, health-step-361

#### Recovery

No restart was recorded: start/restart metrics are both zero, with no opportunities or confirmations. Initial PLAY activation is not established by these counters, so start effectiveness is unknown; the episode remained active through the final observation. [gga-1:cavebots:1996]
Evidence: gga-1:cavebots:1996

#### Execution

The tool layer mostly delivered inputs: 81 completed physical steps, no execution failures, but 13 scripts failed validation and one final step remained pending/unconfirmed. Gameplay outcomes were not formally assessed (0/79), so effectiveness is uncertain. Correlated evidence does show some digging/resource progress (Stone 0→1→2→3), alongside repeated failed digs and attempts at blocks labeled unreachable/indestructible. Long repeated clicks at identical positions and repeated right-click moves produced little verified strategic progress; pixel change alone cannot prove success. [gga-1:cavebots:4] [gga-1:cavebots:548] [gga-1:cavebots:808] [gga-1:cavebots:1996]
Evidence: gga-1:cavebots:4, gga-1:cavebots:548, gga-1:cavebots:808, gga-1:cavebots:1996

#### Strategic LLM

12 requests yielded 11 responses, with one unanswered; response latency averaged 7.65 s and p95 9.16 s. Recommendations largely repeated spatial digging/movement patterns, often using stale or uncertain source spatial information (3 stale, 9 uncertain) and reaching execution roughly 9.03 s after source observation. Their contribution is mixed/uncertain: some recommended actions correlate with digging/resource changes, but many did not advance evidenced construction or defense, and outcomes were not assessed. [0a5b64cd0e3a4446a69dcbe801ecb464] [b5ca2b8c77b74f1bba156c46cc9ca040] [c1837cb21fe24117a19d0af8c76c6954] [recommendation_freshness_metrics]
Evidence: 0a5b64cd0e3a4446a69dcbe801ecb464, b5ca2b8c77b74f1bba156c46cc9ca040, c1837cb21fe24117a19d0af8c76c6954, a4722871b95448189cb592b2e39e23f0, 2d342904c3964a34bbb14896c5553a3f

#### OCR

OCR repeatedly surfaced actionable feedback: “Unreachable block,” “Outer block (indestructible),” and “Error: can't dig here,” plus “Diggable block” and “Order: dig here” in later views. The strategic classifier assessed none of 1,330 recognized message regions, leaving these instructions/failures unconverted into reliable action constraints. [gga-1:cavebots:96] [gga-1:cavebots:356] [gga-1:cavebots:696] [gga-1:cavebots:1824]
Evidence: gga-1:cavebots:96, gga-1:cavebots:356, gga-1:cavebots:696, gga-1:cavebots:1824

#### Memory

Memory retained useful basics—dig adjacent blocks, avoid unreachable/indestructible terrain, and target eastward expansion—but also retained uncertain or contradictory Core-position interpretations and repeated the same failed-dig diagnosis across responses. The displayed memory records are available, but no evidence shows that they were consolidated into a validated, persistent gameplay policy; retained usefulness is therefore mixed. [0a5b64cd0e3a4446a69dcbe801ecb464] [b5ca2b8c77b74f1bba156c46cc9ca040] [2d342904c3964a34bbb14896c5553a3f]
Evidence: 0a5b64cd0e3a4446a69dcbe801ecb464, b5ca2b8c77b74f1bba156c46cc9ca040, 2d342904c3964a34bbb14896c5553a3f

#### Prioritized recommendations

1. Treat OCR/contextual hints as hard action constraints: stop issuing digs on “Unreachable” or “Outer block (indestructible)” targets; click only blocks visibly labeled diggable and adjacent to open ground, then verify before repeating. This directly addresses the repeated invalid digs. (evidence: gga-1:cavebots:356, gga-1:cavebots:696, gga-1:cavebots:1824, gga-1:cavebots:1996)
2. After a successful dig, switch promptly to the objective chain—secure required resources, build a generator, then prioritize defenses/factories—rather than spending long batches on fixed-coordinate clicks or repeated Core moves. Exact build order/costs are not evidenced here, so validate prerequisites in-game. (evidence: gga-1:cavebots:548, gga-1:cavebots:808, gga-1:cavebots:1996)
3. Use fresh observations for spatial recommendations and reduce strategic response/execution delay; the typical source-to-execution lag was about 9 seconds, and all 12 spatial assessments were stale or uncertain. Re-check target state immediately before each action. (evidence: 0a5b64cd0e3a4446a69dcbe801ecb464, a4722871b95448189cb592b2e39e23f0, 2d342904c3964a34bbb14896c5553a3f, bc7de011420a43dca596602898c27cf3)
4. Repair action-script validation and final-step harvesting: 13 scripts were rejected and the last action remained pending. Keep only validated scripts and confirm execution completion before ending the episode. (evidence: dig_above_core, dig_below_core, move_core_right, ac8c20ed8cc84126a67d317fc5771181)

### off_line

**Status:** complete

#### Gameplay

Low final normalized score (0.0576); score peaked at 45 around 71 s but repeated deaths/resets left 7 at end. The objective is to stay on the green line; action-outcome attribution is unavailable (0/136 assessed), so specific steering effects remain uncertain. Screens show the player sometimes far from the line, but pixels alone do not establish why.
Evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:688, gga-1:off_line:1432, gga-1:off_line:1996

#### Recovery

Initial start was confirmed in about 0.8 s. Fourteen restarts were all confirmed, averaging 2.81 s, but the run repeatedly returned to low scores; recovery was operationally reliable, not score-effective. Some restarts took 4.4–8.4 s. Repeated Space attempts are present, but their individual causal effectiveness is not established beyond run-level score resets.
Evidence: ee087d95652642b7bcec29e719b1c0ca, 47e91b1d497d47e4a854f6bfc4c0fe50, 9cd222fef4f54bdfa83a79944bfee343, 4ba6d3ead6504364883a5eacc9888bf4, benchmark_score

#### Execution

Input delivery was mostly reliable: 201 steps completed with no validation or execution failures; 199/202 eligible actions had confirmed physical execution, with one pending and one unverified at the end. Long repeated directional bursts—especially right, down, and diagonals—coincided with score rises in some intervals and subsequent resets in others. Since action outcomes were unassessed and score attribution absent, these are candidate useful/ineffective patterns, not proven effects. Idle intervals also occurred during active-state review windows.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, health-step-176, health-step-191, health-step-236, health-step-321, health-step-351

#### Strategic LLM

15 requests, 5 responses, no recorded failures/timeouts, but no findings and zero correlated executions; recommendations' quality or contribution cannot be determined. No strategic requests or memory entries are supplied.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics, strategic_requests, strategic_memory

#### OCR

Game instructions clearly state: avoid orange squares, collect blue squares, stay on the green line, score time spent on it, steer with arrow keys, and use Space to start. No gameplay failure messages were detected; the repeated OCR list largely re-reads instructions and score screens, not failure notices.
Evidence: gga-1:off_line:4, gameplay_failure_metrics, current_state_metrics, gga-1:off_line:212

#### Memory

No strategic-memory records are supplied, so retained or useful memory cannot be confirmed. The instruction text was available repeatedly, but repeated OCR is not evidence that it was retained as memory or used effectively.
Evidence: strategic_memory, gameplay_failure_metrics, gga-1:off_line:4

#### Prioritized recommendations

1. Prioritize closed-loop line tracking: frequently inspect player position relative to the green line, steer toward it with short corrections, and verify after each burst before continuing. The run lost its 45-point peak and ended at 7; the screenshots show off-line positions, while attribution remains unproven. (evidence: benchmark_score, gga-1:off_line:1432, gga-1:off_line:1664, gga-1:off_line:1996, gameplay_outcome_metrics)
2. Replace long repeated directional/diagonal bursts with shorter adaptive steering and avoid continuing a repeated action without checking the resulting state. Many repeated-action clusters were flagged for visual review, but their individual outcomes are unknown. (evidence: input_activity, gameplay_outcome_metrics)
3. Use the reliable restart path promptly after confirmed game-over, and verify the new active run before issuing steering; investigate the unusually slow restart cases to reduce dead time. (evidence: start_restart_metrics, 4ba6d3ead6504364883a5eacc9888bf4, 9cd222fef4f54bdfa83a79944bfee343)
4. Improve evidence/feedback instrumentation so score, health, and action outcomes are captured and correlated; this run had zero assessed actions and no score/health change coverage, preventing confident discrimination of good versus bad controls. (evidence: gameplay_outcome_metrics, objective_indicator_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Across games, gameplay outcome attribution is largely absent (0 assessed in the supplied assessments), while pixel changes are available; do not use visual change as an effectiveness proxy. Prioritize score, resource, health, and lifecycle-linked action outcomes. [gga-1:asteroid_capitalist:504] [gga-1:blarglike:1988] [gga-1:cavebots:1996] [gga-1:off_line:1996]
- OCR is captured but not converted into strategic constraints: thousands of regions await assessment, including Cavebots messages about unreachable or indestructible blocks. Add selective classification for actionable instructions and failures rather than routing raw OCR wholesale. [gga-1:cavebots:96] [gga-1:cavebots:356] [gga-1:cavebots:696]
- Strategic decisions arrive too late for spatial control: source-to-execution delay is about 9 seconds in Asteroid Capitalist and Cavebots, and 11 seconds in Blarglike. Use fresh state at execution, discard stale advice, and reserve high-latency reasoning for durable plans. [gga-1:asteroid_capitalist:1576] [a4722871b95448189cb592b2e39e23f0] [d7d87801ee8d4e349a2fc39270695e90]
- Validation/execution reporting needs a clear contract: rejected scripts were common in Asteroid Capitalist, Blarglike, and Cavebots; long requested actions were sometimes truncated or left pending in Asteroid Capitalist, with one pending final Cavebots action. Do not treat accepted requests as completed gameplay actions. [gga-1:asteroid_capitalist:1576] [move_left] [dig_above_core] [ac8c20ed8cc84126a67d317fc5771181]

### Game-specific problems

- Asteroid Capitalist: score reached $440 by 68s, then the game returned to menu; the restarted run ended at $50. Fixed-point firing had diminishing returns, and the evidence does not establish why lives were lost. [gga-1:asteroid_capitalist:1296] [gga-1:asteroid_capitalist:1396] [gga-1:asteroid_capitalist:1984]
- Blarglike: score remained 1 on Floor 1 with one nutrient and low battery, indicating failure to complete the nutrient-and-descent objective. Repeated movement lacked a verified route and could waste battery; wall-bumping is plausible but unproven. [gga-1:blarglike:1744] [gga-1:blarglike:1988]
- Cavebots: score 99/600; the run spent time probing/digging but did not evidence generator, turret, or bot-factory construction. Stone rose modestly and Iron remained zero; exact build prerequisites are not established. [gga-1:cavebots:548] [gga-1:cavebots:1996]
- Off Line: score peaked at 45 then ended at 7 across repeated resets. The game explicitly rewards time on the green line and warns against orange squares; long repeated directional bursts were not followed by reliable line tracking. Specific steering causality is unproven. [gga-1:off_line:4] [gga-1:off_line:1432] [gga-1:off_line:1996]

### Transferable gameplay knowledge

- Prefer closed-loop control over open-loop repetition: short action, observe, update state, and stop/replan when score, resource, or position fails to progress. This addresses fixed-point firing, repeated grid movement, repeated digging, and long steering bursts. [gga-1:asteroid_capitalist:1948] [gga-1:blarglike:1744] [gga-1:cavebots:808] [gga-1:off_line:1664]
- Retain stable mechanics, not stale state: preserve verified controls/objectives, but refresh score, resources, positions, and targets from current observations before acting. [gga-1:asteroid_capitalist:1376] [gga-1:blarglike:264] [gga-1:cavebots:356] [gga-1:off_line:4]
- Make strategic advice executable and bounded: one next action or short sequence, with a freshness limit and explicit re-observation before spatial actions. Avoid repeated generic direction sets. [gga-1:asteroid_capitalist:1576] [c7e5f650d1964188b7f035ba5f279859] [2d342904c3964a34bbb14896c5553a3f]

### Script consolidation decisions

- Consolidate Blarglike’s duplicate directional scripts into one validated one-step cardinal movement primitive; keep diagonal combinations disabled until game behavior is verified. The current near-duplicate 150/200 ms variants add choice without evidenced route benefit. [move_up] [move_right_1] [724561f5f152468595161f02193eb6d2]
- For Asteroid Capitalist, replace many fixed-coordinate aim/fire variants with a small parameterized aim-and-fire primitive plus movement option; use short confirmed bursts and retain only scripts that pass validation and honor duration. [aim-fire-center] [aim-right-fire] [gga-1:asteroid_capitalist:1576]
- For Cavebots, consolidate coordinate-specific dig variants into a single adjacent-target dig primitive driven by fresh map classification; keep movement separate and reject targets labeled unreachable/indestructible. Avoid preserving the many tiny coordinate variants without demonstrated benefit. [dig_right_2] [dig_left_of_core] [gga-1:cavebots:356]
- Off Line needs a small cardinal steering primitive with adjustable short duration, not memorized route scripts; no strategic scripts were registered, and the evidence favors reactive line tracking. [gga-1:off_line:1432] [gga-1:off_line:1996]

### Prioritized recommendations

- 1. Implement score-relevant closed-loop policies first: Blarglike route to nutrients then stairs under a battery budget; Cavebots move from resource gathering to validated construction/defense; Off Line track the green line and avoid orange hazards; Asteroid Capitalist adapt aim and movement when score stalls. These are the largest evident gameplay gaps. [gga-1:blarglike:1988] [gga-1:cavebots:1996] [gga-1:off_line:4] [gga-1:asteroid_capitalist:1296]
- 2. Add deterministic outcome attribution and feedback: associate each confirmed action with subsequent score/resource/health/lifecycle deltas, and keep unassessed outcomes explicitly unknown. This enables evidence-based script selection across all four games. [gga-1:asteroid_capitalist:504] [gga-1:blarglike:1988] [gga-1:cavebots:1996] [gga-1:off_line:1996]
- 3. Make OCR actionable selectively: classify game instructions and failure text into constraints, especially Cavebots’ failed/unreachable digs and each game’s objective/HUD. Prefer structured score/resource metrics over noisy OCR for progress. [gga-1:cavebots:96] [gga-1:cavebots:696] [gga-1:asteroid_capitalist:1996]
- 4. Reduce stale strategic control: refresh spatial evidence immediately before execution, set recommendation expiry, and prefer local lightweight control for rapid steering/movement. [gga-1:asteroid_capitalist:1576] [gga-1:blarglike:73100d8da4814ee58303c7d1d7144c6d] [gga-1:cavebots:2d342904c3964a34bbb14896c5553a3f]
- 5. Harden script lifecycle: validate before selection, expose requested-versus-actual duration, and harvest/confirm pending actions before episode end. This improves usable action time and evidence quality, but should follow gameplay-policy changes because delivery alone was mostly reliable. [gga-1:asteroid_capitalist:1576] [ac8c20ed8cc84126a67d317fc5771181]

## Deterministic evidence and metrics

## asteroid_capitalist — v3322-20261223_041943-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2658; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2658.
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

- Average findings length: 85.6 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3322-20261223_041943-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 77 change(s) across Battery: 4 increased and 73 decreased; maximum values changed in 0 reading(s); 77 change(s) overlap verified script executions. Progress attribution: 0 passive, 73 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2403; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2403.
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

- Average findings length: 93.5 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3322-20261223_041943-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 12 change(s) across Energy: 9 increased and 3 decreased; maximum values changed in 0 reading(s); 12 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1330; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1330.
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

- Average findings length: 97.3 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3322-20261223_041943-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1826; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1826.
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
| asteroid_capitalist | 6.26s | 1.86s | 4.06s | 2 | 0 |
| blarglike | 1.40s | 14.22s | 7.81s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 2.81s | 2.68s | 15 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 208 | 171 | 0 | 0 | 0 |
| blarglike | 205 | 129 | 249 | 0 | 0 |
| cavebots | 164 | 0 | 140 | 0 | 0 |
| off_line | 403 | 1 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/77 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/89 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/79 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/136 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 83/90 (92.2%) | 77/90 (85.6%) | 72/90 (80.0%) | 0/90 (0.0%) | 0/90 (0.0%) | 44/90 (48.9%) |
| blarglike | 100/101 (99.0%) | 89/101 (88.1%) | 63/101 (62.4%) | 0/101 (0.0%) | 83/101 (82.2%) | 41/101 (40.6%) |
| cavebots | 81/82 (98.8%) | 79/82 (96.3%) | 0/82 (0.0%) | 70/82 (85.4%) | 0/82 (0.0%) | 25/82 (30.5%) |
| off_line | 199/202 (98.5%) | 136/202 (67.3%) | 0/202 (0.0%) | 0/202 (0.0%) | 0/202 (0.0%) | 195/202 (96.5%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 77 | 0 | 0 | 0 | 0 | 0 | 0/77 |
| blarglike | 89 | 0 | 0 | 0 | 0 | 0 | 0/89 |
| cavebots | 79 | 0 | 0 | 0 | 0 | 0 | 0/79 |
| off_line | 136 | 0 | 0 | 0 | 0 | 0 | 0/136 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 4 | 7.33s / 7.61s | 1.92s / 2.39s | 9.39s / 9.61s | N/A |
| blarglike | 28 | 8.71s / 9.63s | 4.11s / 8.83s | 11.05s / 17.54s | N/A |
| cavebots | 12 | 8.45s / 8.83s | 1.10s / 2.28s | 9.03s / 10.54s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 4 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 3 | 9 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0266 | 0.0332 | 0.0332 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0034 | 0.0061 | 0.0061 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0336 | 0.1826 | 0.1826 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0035 | 208 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0002 | 0.0002 | 9 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.1508 | 0.2671 | 0.3508 | 208 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0008 | 0.1770 | 0.1770 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 208 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0024 | 0.0075 | 208 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0406 | 15.7386 | 15.7386 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.1332 | 7.8257 | 7.8257 | 10 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.1652 | 7.8593 | 7.8593 | 10 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 127.1360 | 177.9624 | 218.1617 | 397 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.4089 | 149.6118 | 218.1617 | 208 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 147.5900 | 182.2914 | 212.5043 | 189 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `386ad96e353b427fa85b508101bdf862`: 15.739s vs 10.000s | N/A | N/A | P01=0.0243, P02=0.0024, P03=0.1826, P04=0.0004, P05=0.0002, P06=0.1831, P07=0.0009, P08=2.0000, P08_processing_duration=0.0007, P09=15.7386, P10=6.2024, P11=6.3850, P12=162.1008, P12_agent_process=100.7911, P12_ppocr_worker_process=162.1008 | 1 |
| asteroid_capitalist | Delayed `caa36c6593c348dda5d9e77cec8f1ca8`: 10.211s vs 10.000s | N/A | N/A | P01=0.0248, P02=0.0032, P03=0.0285, P04=0.0003, P05=0.0000, P06=0.1757, P07=0.1770, P08=1.0000, P08_processing_duration=0.0010, P09=10.2112, P10=7.4000, P11=7.4285, P12=125.7118, P12_agent_process=101.9274, P12_ppocr_worker_process=125.7118 | 1 |
| asteroid_capitalist | Delayed `c05a74dd84b041e289c3e0b1b5a351f3`: 10.174s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0047, P03=0.0317, P04=0.0003, P06=0.1786, P07=0.1412, P08=2.0000, P08_processing_duration=0.0018, P09=10.1740, P12=146.0880, P12_agent_process=102.5998, P12_ppocr_worker_process=146.0880 | 1 |
| asteroid_capitalist | Delayed `93a644e4947f492d81d134f33487a935`: 10.156s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0059, P03=0.0329, P04=0.0003, P06=0.1368, P07=0.1221, P08=3.0000, P08_processing_duration=0.0006, P09=10.1556, P10=7.4205, P11=7.4534, P12=142.1666, P12_agent_process=101.2544, P12_ppocr_worker_process=142.1666 | 1 |
| asteroid_capitalist | Delayed `87a97072b5644bd0a2df925a107e867a`: 10.046s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0021, P03=0.0351, P04=0.0002, P05=0.0000, P06=0.1067, P07=0.0481, P08=3.0000, P08_processing_duration=0.0004, P09=10.0458, P10=6.6883, P11=6.7234, P12=149.9047, P12_agent_process=101.3125, P12_ppocr_worker_process=149.9047 | 1 |
| asteroid_capitalist | Delayed `059fe6443aa849faa4e5364413e471b2`: 10.036s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0042, P03=0.0342, P04=0.0003, P05=0.0000, P06=0.1232, P07=0.0007, P08=3.0000, P08_processing_duration=0.0007, P09=10.0355, P10=6.1622, P11=6.1964, P12=152.4076, P12_agent_process=102.1774, P12_ppocr_worker_process=152.4076 | 1 |
| asteroid_capitalist | Delayed `ee129ef70b0e4300a7da06b10fc6026c`: 10.035s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0042, P03=0.0336, P04=0.0003, P05=0.0001, P06=0.1198, P07=0.0008, P08=2.0000, P08_processing_duration=0.0005, P09=10.0353, P10=7.8257, P11=7.8593, P12=173.8689, P12_agent_process=101.6545, P12_ppocr_worker_process=173.8689 | 1 |
| asteroid_capitalist | Delayed `88f48ed03265449a80046a474a61bc75`: 10.035s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0034, P03=0.0337, P04=0.0005, P05=0.0000, P06=0.1128, P07=0.0003, P08=2.0000, P08_processing_duration=0.0009, P09=10.0347, P10=7.1631, P11=7.1968, P12=160.2613, P12_agent_process=101.2289, P12_ppocr_worker_process=160.2613 | 1 |
| asteroid_capitalist | Delayed `9c13769944be476a8bf255462c50ff4b`: 10.034s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0061, P03=0.0323, P04=0.0002, P05=0.0000, P06=0.1799, P07=0.0005, P08=4.0000, P08_processing_duration=0.0009, P09=10.0336, P10=7.7248, P11=7.7570, P12=184.4342, P12_agent_process=101.2747, P12_ppocr_worker_process=184.4342 | 1 |
| asteroid_capitalist | Delayed `c5f0379aac794d21b9fddcc427e3dc7d`: 10.032s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0030, P03=0.0303, P04=0.0003, P05=0.0000, P06=0.1199, P07=0.0007, P08=1.0000, P08_processing_duration=0.0007, P09=10.0315, P10=7.1032, P11=7.1336, P12=137.0541, P12_agent_process=101.3984, P12_ppocr_worker_process=137.0541 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0315 | 0.0354 | 0.0354 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0030 | 0.0046 | 0.0046 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0348 | 0.5617 | 0.5617 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0023 | 205 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.2479 | 0.8837 | 2.9831 | 205 |
| blarglike | Event loop scheduling delay (P07) | 0.0013 | 4.2177 | 4.2177 | 16 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 205 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0022 | 0.0039 | 205 |
| blarglike | Strategic request interval (P09) | 10.0379 | 10.6696 | 10.6696 | 15 |
| blarglike | Strategic inference duration (P10) | 7.1338 | 8.0832 | 8.0832 | 15 |
| blarglike | Total strategic request duration (P11) | 7.1686 | 8.1171 | 8.1171 | 15 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 135.9596 | 189.7169 | 207.7630 | 395 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.5948 | 157.2121 | 202.6957 | 205 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 160.2122 | 197.7237 | 207.7630 | 190 |
| blarglike | Delayed strategic requests | N/A | N/A | 13 | 13 |
| blarglike | Delayed `d9a3de2f7aad47edae104d28fc3abd42`: 10.670s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0022, P03=0.0344, P04=0.0003, P05=0.0000, P06=2.9831, P07=0.6350, P08=3.0000, P08_processing_duration=0.0017, P09=10.6696, P10=6.3327, P11=6.3671, P12=145.6202, P12_agent_process=108.3809, P12_ppocr_worker_process=145.6202 | 1 |
| blarglike | Delayed `87642109e20943c8aced4d5307976e6a`: 10.563s vs 10.000s | N/A | N/A | P01=0.0323, P02=0.0025, P03=0.5617, P04=0.0003, P05=0.0000, P06=0.1511, P07=0.0011, P08=2.0000, P08_processing_duration=0.0002, P09=10.5632, P10=7.4904, P11=8.0521, P12=158.4832, P12_agent_process=108.0301, P12_ppocr_worker_process=158.4832 | 1 |
| blarglike | Delayed `73100d8da4814ee58303c7d1d7144c6d`: 10.484s vs 10.000s | N/A | N/A | P01=0.0354, P02=0.0031, P03=0.0389, P04=0.0003, P05=0.0000, P06=0.5268, P07=0.4444, P08=2.0000, P08_processing_duration=0.0013, P09=10.4839, P10=7.8309, P11=7.8698, P12=148.9973, P12_agent_process=100.2447, P12_ppocr_worker_process=148.9973 | 1 |
| blarglike | Delayed `d7d87801ee8d4e349a2fc39270695e90`: 10.307s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0030, P03=0.0357, P04=0.0003, P05=0.0000, P06=0.5056, P07=0.2707, P08=3.0000, P08_processing_duration=0.0004, P09=10.3068, P10=7.3608, P11=7.3965, P12=154.1247, P12_agent_process=100.1585, P12_ppocr_worker_process=154.1247 | 1 |
| blarglike | Delayed `e05396119e8f47288f2452d69223010d`: 10.181s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0027, P03=0.0348, P04=0.0007, P05=0.0000, P06=0.4581, P07=0.1461, P08=3.0000, P08_processing_duration=0.0002, P09=10.1814, P10=7.1338, P11=7.1686, P12=160.2858, P12_agent_process=100.3019, P12_ppocr_worker_process=160.2858 | 1 |
| blarglike | Delayed `05a9c2ad4a2847ee9c05f63ba0b22815`: 10.040s vs 10.000s | N/A | N/A | P01=0.0343, P02=0.0038, P03=0.0384, P04=0.0002, P05=0.0000, P06=0.5288, P07=0.0008, P08=3.0000, P08_processing_duration=0.0004, P09=10.0405, P10=7.8468, P11=7.8851, P12=163.7261, P12_agent_process=157.2121, P12_ppocr_worker_process=163.7261 | 1 |
| blarglike | Delayed `3a860705964d438e9c3df73ecafa2369`: 10.038s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0035, P03=0.0353, P04=0.0004, P06=0.1165, P07=0.0022, P08=3.0000, P08_processing_duration=0.0030, P09=10.0381, P10=5.5213, P11=5.5566, P12=168.9756, P12_agent_process=100.8418, P12_ppocr_worker_process=168.9756 | 1 |
| blarglike | Delayed `af2fbb37a12240dea762d4de0dad3b84`: 10.038s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0046, P03=0.0369, P04=0.0003, P06=0.5523, P07=0.0006, P08=2.0000, P08_processing_duration=0.0012, P09=10.0379, P12=153.4756, P12_agent_process=103.2687, P12_ppocr_worker_process=153.4756 | 1 |
| blarglike | Delayed `cc0c5b4f6a9c467fa4bebfd020e3b5fe`: 10.038s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0042, P03=0.0359, P04=0.0004, P05=0.0000, P06=0.1165, P07=0.0008, P08=2.0000, P08_processing_duration=0.0002, P09=10.0376, P10=6.8949, P11=6.9308, P12=165.3596, P12_agent_process=101.3134, P12_ppocr_worker_process=165.3596 | 1 |
| blarglike | Delayed `d9d2004909244341953aa5a104beb3a8`: 10.036s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0033, P03=0.0339, P04=0.0003, P05=0.0000, P06=0.5201, P07=0.0020, P08=3.0000, P08_processing_duration=0.0005, P09=10.0365, P10=8.0832, P11=8.1171, P12=156.2653, P12_agent_process=109.4073, P12_ppocr_worker_process=156.2653 | 1 |
| blarglike | Delayed `76abf7ab1ae84794800fc257ab0fbd2d`: 10.035s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0029, P03=0.0329, P04=0.0003, P05=0.0000, P06=0.4770, P07=0.0008, P08=3.0000, P08_processing_duration=0.0021, P09=10.0348, P10=7.1985, P11=7.2315, P12=174.2678, P12_agent_process=100.2000, P12_ppocr_worker_process=174.2678 | 1 |
| blarglike | Delayed `673e6fa1d73b4daaa68342a9ec68f334`: 10.034s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0027, P03=0.0327, P04=0.0003, P05=0.0000, P06=0.5116, P07=0.0011, P08=2.0000, P08_processing_duration=0.0002, P09=10.0341, P10=7.5826, P11=7.6153, P12=149.3179, P12_agent_process=100.3206, P12_ppocr_worker_process=149.3179 | 1 |
| blarglike | Delayed `c7e5f650d1964188b7f035ba5f279859`: 10.001s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0031, P03=0.0336, P04=0.0006, P05=0.0000, P06=0.0377, P07=0.0015, P08=2.0000, P08_processing_duration=0.0002, P09=10.0007, P10=3.1446, P11=3.1782, P12=173.2472, P12_agent_process=110.1716, P12_ppocr_worker_process=173.2472 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0309 | 0.0346 | 0.0346 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0044 | 0.0095 | 0.0095 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0368 | 0.0397 | 0.0397 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0023 | 0.0041 | 164 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.5088 | 0.8724 | 0.9297 | 164 |
| cavebots | Event loop scheduling delay (P07) | 0.0823 | 0.5432 | 0.5432 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 164 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0008 | 0.0019 | 0.0048 | 164 |
| cavebots | Strategic request interval (P09) | 10.0398 | 10.5836 | 10.5836 | 11 |
| cavebots | Strategic inference duration (P10) | 7.4275 | 9.1692 | 9.1692 | 11 |
| cavebots | Total strategic request duration (P11) | 7.4634 | 9.2059 | 9.2059 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 142.6109 | 195.4298 | 238.9735 | 306 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.6509 | 199.3157 | 238.9735 | 164 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 155.2832 | 177.9118 | 199.6914 | 142 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `bc7de011420a43dca596602898c27cf3`: 10.584s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0058, P03=0.0397, P04=0.0005, P05=0.0000, P06=0.5773, P07=0.5432, P08=1.0000, P08_processing_duration=0.0013, P09=10.5836, P10=7.3481, P11=7.3878, P12=170.4602, P12_agent_process=115.4474, P12_ppocr_worker_process=170.4602 | 1 |
| cavebots | Delayed `d46227737b2b42f080d5241381b05561`: 10.511s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0041, P03=0.0378, P04=0.0012, P05=0.0000, P06=0.5139, P07=0.4723, P08=3.0000, P08_processing_duration=0.0007, P09=10.5111, P10=9.1681, P11=9.2059, P12=141.5224, P12_agent_process=130.5460, P12_ppocr_worker_process=141.5224 | 1 |
| cavebots | Delayed `94adb734dcf348258c496a8abf9ead0e`: 10.477s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0053, P03=0.0389, P04=0.0003, P05=0.0000, P06=0.5290, P07=0.4376, P08=1.0000, P08_processing_duration=0.0008, P09=10.4771, P10=7.2113, P11=7.2502, P12=170.5322, P12_agent_process=103.3539, P12_ppocr_worker_process=170.5322 | 1 |
| cavebots | Delayed `a4722871b95448189cb592b2e39e23f0`: 10.448s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0040, P03=0.0383, P04=0.0002, P05=0.0000, P06=0.5363, P07=0.4095, P08=2.0000, P08_processing_duration=0.0007, P09=10.4484, P10=7.6652, P11=7.7036, P12=150.1692, P12_agent_process=118.5188, P12_ppocr_worker_process=150.1692 | 1 |
| cavebots | Delayed `b5ca2b8c77b74f1bba156c46cc9ca040`: 10.384s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0033, P03=0.0353, P04=0.0002, P05=0.0000, P06=0.5357, P07=0.3479, P08=3.0000, P08_processing_duration=0.0008, P09=10.3839, P10=7.4272, P11=7.4625, P12=132.3623, P12_agent_process=122.6613, P12_ppocr_worker_process=132.3623 | 1 |
| cavebots | Delayed `ad9095e6d866404882c6ab9076e14220`: 10.040s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0095, P03=0.0386, P04=0.0003, P06=0.5352, P07=0.0006, P08=1.0000, P08_processing_duration=0.0011, P09=10.0398, P12=187.7277, P12_agent_process=104.0018, P12_ppocr_worker_process=187.7277 | 1 |
| cavebots | Delayed `df10e7180e4f4b549516537fd1e10e0d`: 10.038s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0059, P03=0.0358, P04=0.0005, P05=0.0000, P06=0.5024, P07=0.0017, P08=2.0000, P08_processing_duration=0.0002, P09=10.0381, P10=7.4275, P11=7.4634, P12=142.5592, P12_agent_process=185.7103, P12_ppocr_worker_process=142.5592 | 1 |
| cavebots | Delayed `be47d51fb74541068703856707e562a4`: 10.036s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0042, P03=0.0348, P04=0.0004, P05=0.0000, P06=0.5116, P07=0.0005, P08=2.0000, P08_processing_duration=0.0007, P09=10.0361, P10=8.9533, P11=8.9881, P12=153.2292, P12_agent_process=162.5445, P12_ppocr_worker_process=153.2292 | 1 |
| cavebots | Delayed `2d342904c3964a34bbb14896c5553a3f`: 10.035s vs 10.000s | N/A | N/A | P01=0.0282, P02=0.0049, P03=0.0334, P04=0.0004, P05=0.0000, P06=0.1295, P07=0.0013, P08=3.0000, P08_processing_duration=0.0004, P09=10.0352, P10=6.8719, P11=6.9054, P12=165.0602, P12_agent_process=238.9735, P12_ppocr_worker_process=165.0602 | 1 |
| cavebots | Delayed `c1837cb21fe24117a19d0af8c76c6954`: 10.034s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0029, P03=0.0333, P04=0.0002, P05=0.0000, P06=0.5403, P07=0.0006, P08=1.0000, P08_processing_duration=0.0001, P09=10.0344, P10=7.5130, P11=7.5463, P12=165.8878, P12_agent_process=103.0445, P12_ppocr_worker_process=165.8878 | 1 |
| cavebots | Delayed `94da565d331a4c15bee6e4fcae5563b2`: 10.032s vs 10.000s | N/A | N/A | P01=0.0253, P02=0.0046, P03=0.0303, P04=0.0014, P05=0.0000, P06=0.1376, P07=0.0008, P08=1.0000, P08_processing_duration=0.0009, P09=10.0316, P10=9.1692, P11=9.1994, P12=177.0978, P12_agent_process=136.9795, P12_ppocr_worker_process=177.0978 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0006 | 0.0006 | 15 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0014 | 0.0014 | 15 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0017 | 0.0017 | 15 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0006 | 403 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 5 |
| off_line | Gameplay callback duration (P06) | 0.0874 | 0.1929 | 0.4846 | 403 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0007 | 0.0007 | 15 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 403 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0007 | 0.0059 | 403 |
| off_line | Strategic request interval (P09) | 6.8204 | 9.9996 | 9.9996 | 14 |
| off_line | Strategic inference duration (P10) | 2.0400 | 3.7768 | 3.7768 | 15 |
| off_line | Total strategic request duration (P11) | 2.0409 | 3.7785 | 3.7785 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 129.5828 | 236.0266 | 292.7696 | 788 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.3047 | 135.4782 | 200.2674 | 403 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 183.5452 | 248.9276 | 292.7696 | 385 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2658 | 0 | 2658 | 0 |
| blarglike | 2403 | 0 | 2403 | 0 |
| cavebots | 1330 | 0 | 1330 | 0 |
| off_line | 1826 | 0 | 1826 | 0 |
