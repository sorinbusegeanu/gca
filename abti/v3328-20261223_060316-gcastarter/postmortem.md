# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $200 by 61.6s, then the run ended and the game restarted; the second run finished at $80. Final benchmark raw score was $80 (normalized 0.0347). There was little progress at first, then score rose during the first run; the long repeated firing pattern and subsequent low-scoring restart indicate inconsistent target engagement. Deterministic outcome attribution is absent, so particular actions cannot be labeled effective or ineffective with confidence. The screenshots show enemies, projectiles, remaining lives and score, but pixel changes alone do not establish which input caused a kill.
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:136, gga-1:asteroid_capitalist:572, gga-1:asteroid_capitalist:872, gga-1:asteroid_capitalist:1140, gga-1:asteroid_capitalist:1428, gga-1:asteroid_capitalist:1996

#### Recovery

Start and restart both succeeded (2/2 confirmed), averaging 4.95s; initial start took 6.05s and restart 3.85s. The screenshot at 71.4s shows the $200 completion menu; by 73.6s the score record resets to 0, consistent with a new run. The second run accrued $80 by the end. No failure message was detected, so exact death/restart cause is unknown.
Evidence: gga-1:asteroid_capitalist:1428, gga-1:asteroid_capitalist:1448, gga-1:asteroid_capitalist:1996

#### Execution

No script validation or execution failures were counted, but action-outcome assessment is 0/89. Many repeated 200ms actions and several long requested strategic actions were physically completed only partially (e.g. 3s requests ran for 200–400ms); strategic execution records were unconfirmed. The repeated S+fire at fixed aim [0.5,0.25] over ~61s is poorly adaptive as a pattern, although whether individual actions hit or missed is unknown. Some score gains occurred amid firing, but correlation alone cannot attribute them. One action with a 3s requested hold completed for 200ms at the end of the run.
Evidence: 1a5d56f522ef4e6ab7671d4a71d65560, 23a8d0b65c2b4d48bfba22859ae4d8e5, c25dbc816bc242a88d5addd6840bf011, 053d51d98a104dbc905a7d1b9a0a9eca, gameplay_outcome_metrics

#### Strategic LLM

Eight responses completed, one failed with HTTP 502 and one remained unanswered; mean latency was 7.66s (p95 8.26s). Findings generally identified the controls, enemy clusters, and need to aim/fire, but repeated broad directional suggestions were weakly grounded or stale by execution. No recommendation was deterministically correlated to a score change. Response at 80–86.6s recommended aiming right based on an 80s frame, but execution was unconfirmed and the game had already restarted around 73s—likely a stale context mismatch. One 89s response recommended fly-up despite unclear relevance; contribution remains uncertain.
Evidence: strategic_llm, 1e36df9943c24cf799c06376ce79b35f, 49873052a30045c58743f8eed9052ae9, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. Significant visible instructions: use WASD/arrow keys to move and mouse to aim/shoot; the objective is to earn money by destroying rival ships. No execution failure messages were captured; one strategic request returned HTTP 502. Failure cause and message text are otherwise unknown.
Evidence: gga-1:asteroid_capitalist:4, strategic_llm, gameplay_failure_metrics

#### Memory

Strategic memory retained useful mechanics and visual cues: WASD movement, mouse aim, hold left to fire, enemies are red, asteroids are hazards, and score comes from kills. It also repeatedly retained target-cluster advice. However, it did not consistently incorporate execution reliability, current score/lives or action outcomes; the 80s finding described score as $0 despite the trace showing $200 before the restart, so memory quality/retention across the reset was inconsistent.
Evidence: strategic_memory, 1e36df9943c24cf799c06376ce79b35f, gga-1:asteroid_capitalist:1428

#### Prioritized recommendations

1. Replace the prolonged fixed S+fire/[0.5,0.25] loop with shorter, verified aim-and-fire bursts directed at current enemy clusters; reassess after each burst and change aim when score does not rise. This is the clearest opportunity to improve kills, but specific hit rates remain unmeasured. (evidence: input_activity, gameplay_outcome_metrics, gga-1:asteroid_capitalist:572, gga-1:asteroid_capitalist:1140)
2. Fix action duration/confirmation handling for strategic scripts: requested 2–3s actions often ran only 0.2–0.4s and remained unconfirmed. Confirm actual hold duration before evaluating strategy or issuing retries. (evidence: script_execution, 23a8d0b65c2b4d48bfba22859ae4d8e5, c25dbc816bc242a88d5addd6840bf011, 053d51d98a104dbc905a7d1b9a0a9eca)
3. Make strategic recommendations use fresh observations and score/life state, and avoid 7–8s response delays where the game can end or restart before execution. Reject or refresh recommendations whose source predates a lifecycle transition. (evidence: strategic_llm, recommendation_freshness_metrics, 1e36df9943c24cf799c06376ce79b35f, gga-1:asteroid_capitalist:1428)
4. Add per-action before/after score and life capture so repeated patterns can be classified as effective, ineffective, or uncertain rather than relying on visual motion alone. (evidence: gameplay_outcome_metrics, current_state_metrics, input_activity)

### blarglike

**Status:** complete

#### Gameplay

Score remained very low: raw 2 (normalized 0.00111), with play apparently stuck on Floor 1. Repeated directional sweeps—especially long down/up/right runs—spent moves without a clear route to stairs or reliable resource collection. Evidence does not support classifying individual actions as effective/ineffective: outcome assessment is 0/74, and most execution records lack score/resource deltas. Screenshots do show Nutrients/Score rising from 1 to 2 by late play, but do not establish which action caused it.
Evidence: score_progression, representative_screenshots, gameplay_outcome_metrics, input_activity, executions

#### Recovery

Initial start was confirmed in about 1.4 s. One restart was confirmed, but took about 11.0 s; effectiveness is unclear because no post-restart success/result is directly attributed to it. Several restart-labelled arrow actions appear in the trace, but the game instructions specify R for restart, so they should not be treated as reliable restart attempts. A later R input is recorded, but no corresponding recovery outcome is shown.
Evidence: start_restart_metrics, executions, game_context

#### Execution

Input delivery was mostly reliable: 103 steps completed, with zero validation or execution failures; 73/74 eligible executions were physically confirmed. However, execution success did not translate into demonstrated goal progress. The game is turn-based, charges battery for every move including wall bumps, and ignores presses during animation; repeated multi-step sweeps and idle intervals therefore risk wasting battery or obscuring whether a step registered. Some records show unusually long action durations and one pending/unverified execution.
Evidence: script_execution, input_activity, executions, game_context

#### Strategic LLM

Strategic advice correctly identified the score formula and the need to balance nutrients, batteries, and stairs, but contribution was weak. Recommendations were generic cardinal moves, repeatedly based on stale snapshots and sometimes contradictory state estimates; one response had no source screenshot available. The measured LLM latency was substantial (mean 6.42 s, p95 8.61 s), and 16 requests yielded 14 responses with one unanswered terminal request. Evidence cannot establish that any particular recommendation caused score gain or loss.
Evidence: strategic_llm, strategic_memory, strategic_performance_metrics, gameplay_outcome_metrics

#### OCR

No OCR text regions, recognized failure messages, or classified failures were recorded. Thus no significant in-game failure instruction/message was detected in the trace. The supplied game rules do provide important instructions: press any key to begin; use one-step arrows; use R after battery depletion to restart; every move costs battery. Screenshots suggest batteries/nutrients and stairs are visible, but exact item interpretation from images alone remains uncertain.
Evidence: gameplay_failure_metrics, game_context, representative_screenshots

#### Memory

The useful retained strategic memory was the score rule (floor × nutrients), battery cost per move, and the general goal of collecting nutrients then descending. It was not effectively retained as an actionable route: later findings repeatedly re-estimated player/item locations and alternated priorities, while battery readings and item distances appear inconsistent. Memory validity is recorded, but its contribution to successful navigation is unproven.
Evidence: strategic_memory, game_context, representative_screenshots

#### Prioritized recommendations

1. Replace blind multi-step directional sweeps with a short-horizon, screenshot-grounded route: identify the player, a reachable nutrient or battery, and the stairs; take one grid step, wait for animation, then re-observe before continuing. Avoid wall bumps and stop pursuing a target when the observed position fails to advance. (evidence: game_context, input_activity, representative_screenshots, gameplay_outcome_metrics)
2. Use an explicit battery budget and prioritize high-value reachable nutrients, collecting batteries only when the route cost is worthwhile; descend once expected remaining nutrient gain no longer justifies the move cost. The score formula rewards floor depth times nutrients, so avoid both premature descent and aimless farming. (evidence: game_context, strategic_memory, score_progression)
3. Make strategy requests use the freshest available screenshot/state and include current battery, nutrient count, player location, and target paths; reject generic direction-only advice when spatial evidence is stale or missing. Reduce unnecessary strategic calls or latency-sensitive waiting. (evidence: strategic_llm, strategic_memory, strategic_performance_metrics)
4. Harden lifecycle handling: begin promptly, detect battery depletion/mission-success text, then send the documented R key and verify a fresh playable state before resuming. Do not use arrow keys as restart substitutes. (evidence: game_context, start_restart_metrics, executions)
5. Improve outcome instrumentation so each confirmed move can be linked to before/after position, battery, nutrients, floor, and score; this run cannot distinguish effective from ineffective moves despite high physical execution coverage. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, executions)

### cavebots

**Status:** complete

#### Gameplay

Score reached 99 seconds (0.165 normalized) by the 100-second trace, but the objective was not achieved: there is no evidence of a 600-second survival or mutant-base destruction. Energy rose from 20 to 29, while Iron and Stone remained 0; the run did not establish an apparent economy or defense. Gameplay spent much of its time probing dig/move targets and scrolling, while the Core ended outside the wall in the final screenshot. Pixel changes are not enough to attribute success to individual actions; outcomes were not systematically assessed.
Evidence: gga-1:cavebots:4, gga-1:cavebots:1748, gga-1:cavebots:1996, health-step-1, stop-final

#### Recovery

No start or restart events are recorded (start_count=0, restart_count=0), so effectiveness cannot be established. The screenshot evidence shows continued play rather than an observed defeat-and-restart cycle. One scroll-left execution remained unverified; otherwise execution metrics report 79 completed steps and no script validation or execution failures.
Evidence: gga-1:cavebots:1996, bec47eb588504cb08ae5d474d07c185e

#### Execution

The clearest useful patterns were a few digs selected against particular coordinates, but none can be confidently labeled effective from deterministic outcomes: the assessed-outcome count is zero. The trace shows 9 positive Energy changes, 8 correlated with executions and 1 passive; this does not prove any specific action caused the increases. Repeated right-clicks, repeated E presses, and extensive ArrowRight scrolling consumed actions without tracked resource, score, health, or screenshot-paired outcome evidence. Some strategic actions executed physically, but recommendation-to-execution freshness is unmeasured and several source screenshots were unavailable.
Evidence: gga-1:cavebots:4, gga-1:cavebots:1996, gameplay_outcome_metrics, objective_indicator_metrics, input_activity, 67a07be0fed142308f06b39a9c78f988, scroll_right

#### Strategic LLM

The strategic agent generated 11 findings from 12 requests (11 responses, 1 unanswered), averaging about 99 words and 7.85 seconds latency. Its recommendations recognized resource starvation and proposed digging/building, but repeated speculative coordinate guesses and contradictory Core-location descriptions weakened quality. The late scroll-right recommendation repeated across three executions and did not itself advance the economy; no recommendation is shown to have produced verified score benefit. Strategic contribution is therefore uncertain, with no confirmed build or battle-defense action.
Evidence: strategic_llm, 2905789a28ba4182aa713faeaf7c6d2b, 67a07be0fed142308f06b39a9c78f988, d473425018d14919a16096fb6e529414

#### OCR

No OCR text-region or failure-message detections were recorded. Screenshots visibly show “Outer block (indestructible)” and “Unreachable block,” corroborating why boundary or inaccessible targets were problematic; however, no failure-message counts or coordinates are available from OCR metrics.
Evidence: gga-1:cavebots:332, gga-1:cavebots:1240, gameplay_failure_metrics

#### Memory

Strategic memory retained useful context that Energy regenerated at +1/s, resources were 0, and digging/building was needed; it also carried forward repeated failure context. But its location estimates and hypotheses changed substantially and sometimes conflicted, and it did not retain a verified successful dig/build sequence. Memory usefulness is partial; persistent retention across episodes cannot be assessed from this single episode.
Evidence: c009c32888d54e58b2a98948e1d649c2, f0a2470465ac4eb4a1a69d05d6916cab, 6ad4938c06d149ce9f3edc5ac02cffe1, 67a07be0fed142308f06b39a9c78f988

#### Prioritized recommendations

1. Make economy progression the first objective: locate and confirm a reachable resource block, then verify Iron/Stone changes after each dig before repeating or moving on. Stop speculative repeats when resources do not change; only build once affordability and placement are confirmed. (evidence: gga-1:cavebots:4, gga-1:cavebots:1748, gga-1:cavebots:1996, gameplay_outcome_metrics, objective_indicator_metrics)
2. Use current screenshot-grounded coordinates and hover/tooltips to avoid indestructible outer blocks and unreachable targets. Re-localize the Core after camera movement rather than relying on stale or inconsistent coordinates. (evidence: gga-1:cavebots:332, gga-1:cavebots:1240, gga-1:cavebots:1528, 67a07be0fed142308f06b39a9c78f988)
3. After securing resources, prioritize a defensible build plan (generator, turret, then bot factory as affordable) and verify each placement and its resource/health effect. The trace contains no confirmed building or defensive setup despite the east-side threat. (evidence: gga-1:cavebots:1528, gga-1:cavebots:1748, script_changes, gameplay_outcome_metrics)
4. Reduce low-information repeated clicks and long camera-scroll sequences; use short, targeted actions followed by an observation check. Track before/after resource, Core health, and battle state to distinguish effective from ineffective actions. (evidence: input_activity, gameplay_outcome_metrics, gga-1:cavebots:1996)
5. Improve strategic memory and tool feedback: preserve verified coordinates, exact failure text, successful/failed action outcomes, and resource deltas; flag unverified hypotheses and stale screenshots. No restart recommendation can be assessed without recorded start/restart opportunities. (evidence: strategic_memory, current_state_metrics, recommendation_freshness_metrics, start_restart_metrics)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0384; raw 6), with intermittent gains followed by repeated resets to low scores. The screenshot sequence shows play in progress around 18.6s and 50.8s, but title/game-over screens at 30.4s, 38.8s, 67.4s, and 99.6s. Exact per-action effectiveness is unmeasured: outcome assessment is 0/192, and pixel/health/resource change coverage is zero. Thus score drops align with apparent resets, but the trace does not establish which inputs caused them.
Evidence: gga-1:off_line:4, gga-1:off_line:372, gga-1:off_line:608, gga-1:off_line:776, gga-1:off_line:1016, gga-1:off_line:1348, gga-1:off_line:1572, gga-1:off_line:1992

#### Recovery

Initial start was confirmed and relatively prompt (0.82s). Fourteen restarts were recorded, averaging 3.13s; 13 were confirmed and one remained unconfirmed. The final confirmed restart took 6.84s. Recovery worked repeatedly, but frequent deaths/restarts and variable delays consumed run time; the trace does not identify the cause of individual deaths.
Evidence: 773e121df7ba413a8c9e9c1a4a0f8d48, 033e7775ad4f468ca31f966308907884, 6bea9295ef8f4897a50acb29f6aea93b

#### Execution

Execution reliability was strong: 191/192 eligible actions completed and were physically confirmed; no validation or execution failures were counted. Patterns included repeated 200ms directional holds and combinations, including five-repeat bursts of Right, Down+Left, and Right+Up; idle bursts also occurred. These are observed patterns, not proven effective or ineffective: action-outcome attribution is absent. One ArrowUp action near the end was unverified.
Evidence: 7234cd55cc2e4cecb042c28811ca736f, 073af42626c145e6b32ebcd5d446440e, 95987913ed764ba0ac2df4e804612d57, 1f8b6ad16d2948c6a40c97e277e4cc57, bac0b1243839487992cb13799ea2aae0, 09ea29dae7c04b7a8eaf3a8877cd061f

#### Strategic LLM

Strategic service completed 13 responses from 16 requests, with no recorded errors or timeouts and mean response latency about 1.03s. However, no findings were recorded and no strategic requests or recommendations are supplied for correlation, so recommendation quality or contribution to score cannot be judged.
Evidence: gga-1:off_line

#### OCR

No OCR-recognized failure messages, classified messages, or target coordinates were recorded. Screenshots visibly display the game instructions; title screens prompt Space to start, say score is time on the green line, recommend blue squares for health, and warn against orange squares. No specific failure message is evidenced.
Evidence: gga-1:off_line:4, gga-1:off_line:608, gga-1:off_line:1992

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be assessed; do not infer that none existed beyond the supplied trace.

#### Prioritized recommendations

1. Improve continuous line-following control: observe player position relative to the green line and use short, corrective steering rather than long repeated fixed-direction bursts. Validate with before/after state and score/health measurements; the present evidence cannot prove these bursts caused deaths. (evidence: gga-1:off_line:372, gga-1:off_line:776, gga-1:off_line:1016, gga-1:off_line:1572)
2. Add explicit state-aware recovery: detect title/death state, issue Space promptly, then verify active gameplay before steering. This targets the 14 restarts and long-tail delays, including 6.84s. (evidence: 033e7775ad4f468ca31f966308907884, 6bea9295ef8f4897a50acb29f6aea93b, gga-1:off_line:1992)
3. Instrument action outcomes by correlating each action with subsequent line position, health, score, and screenshots; current outcome assessment is 0/192, preventing reliable identification of good and bad controls. (evidence: gga-1:off_line)

## Cross-game assessment

**Status:** complete

### Common harness defects

- All four games have zero per-action outcome assessments and zero pixel, score-change, health-change, or resource-change coverage. Near-complete physical execution therefore confirms input delivery, not gameplay effectiveness; keep causal claims and score attribution conservative. [gameplay_outcome_metrics]
- Strategic guidance is poorly coupled to execution: recommendation freshness is unmeasured across games, while long response latency and unconfirmed or partial actions make stale or unfinished advice plausible. [recommendation_freshness_metrics; strategic_llm; script_execution]
- Action and lifecycle confirmation needs a consistent boundary: distinguish requested from actual holds, verify the resulting playable state after start/restart, and avoid counting queued or partial inputs as completed strategy. [script_execution; lifecycle_and_recovery]

### Game-specific problems

- asteroid_capitalist: raw score $80 (normalized 0.0347), after $200 progress then a restart; a prolonged fixed aim/fire pattern was not adaptive, and several multi-second requested actions ran only 200–400 ms and were unconfirmed. [gga-1:asteroid_capitalist:1428; gga-1:asteroid_capitalist:1996; script_execution]
- blarglike: raw score 2 (normalized 0.00111); progress appears confined to Floor 1 despite high input completion. Repeated directional sweeps risk battery waste and failed to establish a route to nutrients and stairs; one restart took about 11 seconds. [score_progression; game_context; start_restart_metrics]
- cavebots: raw score 99 (normalized 0.165), but no objective completion or economy/defense was established: Iron and Stone remained at zero. Many speculative digs/clicks and scrolling did not translate into verified resource gains or a build plan. [gga-1:cavebots:1748; gga-1:cavebots:1996; objective_indicator_metrics]
- off_line: raw score 6 (normalized 0.0384) with 14 restarts and recurring title/game-over screens. The run used repeated fixed directional bursts rather than verified line-following correction; deaths' causes remain unproven. [score_progression; lifecycle_and_recovery; gga-1:off_line:608; gga-1:off_line:1992]

### Transferable gameplay knowledge

- Use short action-observation loops when position, targets, or hazards matter; verify movement or objective state before repeating. This directly suits turn-based Blarglike navigation, Cavebots targeting, and Off-Line steering. [game_context; representative_screenshots; gga-1:off_line:372]
- Keep mechanics distinct by game: Blarglike scores floor × nutrients and charges battery per move; Cavebots needs resource acquisition before affordable building; Asteroid Capitalist requires mouse aim/fire plus movement; Off-Line rewards time on the green line and warns against orange squares. [game_context; gga-1:asteroid_capitalist:4; gga-1:off_line:4]
- Retain only verified state and action outcomes in strategic memory. Stale or contradictory coordinates/state estimates cannot safely drive a reusable route. [strategic_memory; recommendation_freshness_metrics]

### Script consolidation decisions

- Consolidate repeated low-level directional and aim/fire variants into parameterized primitives (direction, target, duration), retaining separate game-specific controllers because the same movement has different costs and objectives. [script_changes; input_activity]
- For Blarglike, retain documented start/restart and single-step movement primitives; retire blind long sweeps as default policy. For Cavebots, retain tested scroll and click/dig primitives only as tools, not fixed coordinate plans; require resource-delta verification before reuse. [script_changes; game_context; objective_indicator_metrics]
- For Asteroid Capitalist, replace duplicate fixed-coordinate firing scripts with a short-burst aim/fire primitive that accepts a fresh target and confirms actual hold duration. For Off-Line, prefer a steering/correction primitive; no reusable strategic script evidence is supplied. [script_changes; script_execution; input_activity]

### Prioritized recommendations

- P1 — Repair outcome instrumentation across games: capture before/after score, position, health, and relevant resources per confirmed action. Without it, the benchmark can rank final scores but cannot validate which scripts improve them. [gameplay_outcome_metrics; measurement_coverage]
- P2 — Prioritize high-upside gameplay fixes: Blarglike needs a battery-budgeted path to reachable nutrients and stairs; Cavebots needs a confirmed resource-gathering loop followed by affordable verified builds; Off-Line needs short corrective line-following; Asteroid Capitalist needs adaptive target-based firing. [game_context; objective_indicator_metrics; score_progression; gga-1:off_line:372]
- P3 — Fix actual-hold and completion semantics before strategic tuning: cap or split long actions deliberately, report actual duration, and re-observe after partial/pending steps. This is particularly important for Asteroid Capitalist's unconfirmed 2–3 second actions. [script_execution; 23a8d0b65c2b4d48bfba22859ae4d8e5; c25dbc816bc242a88d5addd6840bf011]
- P4 — Make lifecycle recovery state-aware and efficient: verify active play after documented start/restart inputs; reduce wasted downtime after resets, especially Off-Line's 14 restarts and Blarglike's slow restart. [lifecycle_and_recovery; start_restart_metrics]
- P5 — Gate strategic advice on fresh observations and known state; reduce reliance on slow generic recommendations and invalidate context after restart or camera movement. [strategic_llm; recommendation_freshness_metrics; strategic_memory]

## Deterministic evidence and metrics

## asteroid_capitalist — v3328-20261223_060316-gcastarter_r01_01_asteroid_capitalist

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

- Average findings length: 90.0 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3328-20261223_060316-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 54 change(s) across Battery: 8 increased and 46 decreased; maximum values changed in 0 reading(s); 54 change(s) overlap verified script executions. Progress attribution: 0 passive, 48 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 93.4 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3328-20261223_060316-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 8 change(s) overlap verified script executions. Progress attribution: 1 passive, 6 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 99.4 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3328-20261223_060316-gcastarter_r01_04_off_line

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
| asteroid_capitalist | 6.05s | 3.85s | 4.95s | 2 | 0 |
| blarglike | 1.40s | 10.97s | 6.19s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.82s | 3.13s | 2.98s | 15 | 1 |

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
| asteroid_capitalist | 88/89 (98.9%) | 0/89 (0.0%) | 0/89 (0.0%) | 0/89 (0.0%) | 0/89 (0.0%) | 36/89 (40.4%) |
| blarglike | 73/74 (98.6%) | 0/74 (0.0%) | 0/74 (0.0%) | 0/74 (0.0%) | 0/74 (0.0%) | 47/74 (63.5%) |
| cavebots | 78/79 (98.7%) | 0/79 (0.0%) | 0/79 (0.0%) | 0/79 (0.0%) | 0/79 (0.0%) | 35/79 (44.3%) |
| off_line | 191/192 (99.5%) | 0/192 (0.0%) | 0/192 (0.0%) | 0/192 (0.0%) | 0/192 (0.0%) | 181/192 (94.3%) |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.1213 | 10.2089 | 10.2089 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0394 | 10.5885 | 10.5885 | 15 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0616 | 10.4522 | 10.4522 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 5.3982 | 9.9549 | 9.9549 | 15 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
