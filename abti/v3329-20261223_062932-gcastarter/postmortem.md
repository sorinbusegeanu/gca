# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Final raw score was $60 and normalized score 0.06597. Score advanced in bursts within lives, peaking at $380, $300, $250, and $220 before each reset; later lives produced much smaller gains. Four restarts provided additional scoring opportunities, but the run did not preserve or surpass earlier-life highs. The metrics do not assess individual execution outcomes, so effectiveness of most actions is uncertain. Repeated stationary fire and directional fire are observable patterns; score movement nearby does not establish causality.
Evidence: benchmark_score.scoring_records, benchmark_score.raw_score, benchmark_score.normalized_score, metrics.trace_metrics.gameplay_outcome_metrics, metrics.trace_metrics.input_activity.repeated_action_candidates_requiring_visual_result_check, score_progression

#### Recovery

Start and all four restarts were confirmed (five total), averaging 4.23 s overall; initial start averaged 7.60 s and restarts 3.39 s. Score resets near 80, 148, 214, and 272 s align with restart opportunities, and score then resumed increasing. This shows recovery was operationally effective at restarting, but did not prevent repeated life-loss/reset cycles or sustain high scores. No failure messages were detected; exact death cause is uncertain.
Evidence: start_restart_metrics, score_progression, metrics.trace_metrics.current_state_metrics

#### Execution

No script validation or execution failures were counted; 206 steps completed and one was unverified. However, strategic-script representative records often show requested 1.5–10 s actions actually running only 0.2–0.6 s and remaining unconfirmed/pending, limiting confidence in intended maneuvers. Long stretches repeat left-click at a fixed normalized position (0.125, 0.4), with no movement or fresh aim; outcome metrics assessed 0/226 eligible executions. Thus neither the repeated fire nor specific directional actions can be labeled reliably effective/ineffective from this trace; large score changes can be associated in time but causality is not established.
Evidence: metrics.trace_metrics.script_execution, metrics.trace_metrics.input_activity.repeated_action_candidates_requiring_visual_result_check, metrics.trace_metrics.gameplay_outcome_metrics, executions

#### Strategic LLM

The strategic agent generally recognized the objective, visible enemy clusters, and mouse-aim/left-fire plus WASD controls, but recommendations were often generic and repeated cardinal-direction/aim scripts rather than measured target selection or adaptation to score/lives. The record includes useful recognition that shots might be missing and calls to verify kills, yet it repeatedly continued similar patterns despite weak later score gains. Requests were slow (mean 7.75 s, p95 8.78 s); 3 failed with HTTP 502 and 1 was unanswered. Many recommendations used unavailable source screenshots, and no execution-to-recommendation freshness/outcome measurements were correlated, so contribution to score is uncertain.
Evidence: metrics.trace_metrics.strategic_llm, metrics.trace_metrics.recommendation_freshness_metrics, strategic_requests, strategic_memory, script_changes

#### OCR

OCR recognized 7,475 text regions, but none were classified as failure messages; 7,475 remain awaiting strategic assessment. Many sampled recognitions are low-confidence symbols or noisy readings. Score OCR sometimes reports plausible dollars but also contradictory values, so the deterministic score progression is more dependable. Missing failure text does not prove no deaths occurred.
Evidence: metrics.trace_metrics.gameplay_failure_metrics, metrics.trace_metrics.current_state_metrics, representative_ocr_messages, score_progression

#### Memory

Strategic memory retained useful baseline mechanics and spatial observations: score comes from kills, aim with mouse, fire with left button, and maneuver with WASD; enemy clusters and player locations were periodically noted. It also retained execution history and uncertainty about whether firing had confirmed kills. However, findings were inconsistent (e.g., shifting score/lives and erroneous objective interpretations) and repeated generic advice; useful learning about which aim/movement pattern reliably scores was not established. No retained memory across episodes can be assessed from this single episode.
Evidence: strategic_memory, strategic_requests, game_context, metrics.trace_metrics.gameplay_outcome_metrics

#### Prioritized recommendations

1. Replace the fixed-position click loop with a short-horizon feedback controller: aim at a currently observed enemy cluster, fire, then compare score and lives after a brief interval; retain a pattern only when score gain is confirmed and survival is maintained. The trace shows large score losses/reset cycles and zero assessed action outcomes, so this is the clearest score-optimization opportunity. (evidence: score_progression, metrics.trace_metrics.input_activity.repeated_action_candidates_requiring_visual_result_check, metrics.trace_metrics.gameplay_outcome_metrics)
2. Fix or explicitly handle strategic actions being truncated to ~200 ms and marked pending/unconfirmed despite multi-second requested durations. Verify physical completion before attributing progress or issuing dependent actions; otherwise use intentionally short verified bursts. (evidence: metrics.trace_metrics.script_execution, executions, strategic_requests)
3. Prioritize survival-aware movement when lives fall, and restart promptly only after confirming the last-life/menu state; record score before/after each life transition to avoid conflating resets with action effects. (evidence: start_restart_metrics, score_progression, metrics.trace_metrics.current_state_metrics)
4. Improve strategic reliability and latency: reduce repeated generic requests, provide valid current screenshots, and recover from 502/unanswered requests without delaying tactical action. No current evidence proves that lowering latency alone raises score, but slow responses and unavailable frames undermine timely adaptation. (evidence: metrics.trace_metrics.strategic_llm, strategic_requests, metrics.trace_metrics.recommendation_freshness_metrics)
5. Treat OCR as a noisy auxiliary signal: prioritize deterministic score/lifecycle metrics and target the HUD regions with validation before using OCR-derived lives or score to change strategy; classify candidate instructions/messages rather than leaving all recognized regions awaiting assessment. (evidence: metrics.trace_metrics.gameplay_failure_metrics, metrics.trace_metrics.current_state_metrics, representative_ocr_messages)

### blarglike

**Status:** complete

#### Gameplay

Very poor outcome: score stayed at 1, on Floor 1 with 1 nutrient through the end; no descent or meaningful score growth is evidenced. Actions were often exploratory/reversing and spent battery without documented resource/score gains. The outcome assessor has no per-action labels (0/219 assessed), so specific action efficacy is uncertain. [Uncertainty: the sampled trace does not establish which individual moves hit walls or collected items.]
Evidence: gga-1:blarglike:5992, health-step-1011, gga-1:blarglike:5500, gga-1:blarglike:5840

#### Recovery

Initial start was confirmed in 2.8 s. Four restarts were all confirmed, averaging 13.38 s (range 8.56–16.10 s), but recovery did not lead to improved score: sampled scores repeatedly returned/remained at 1. Restart effectiveness is therefore operationally successful but gameplay benefit is not shown. [Uncertainty: score returns to 1 may reflect a fresh run rather than a failed restart.]
Evidence: bf81b2c8a74f4603b419be3e7f3e9293, 790c8ab4e7324d14a45148206685fcdb, 29d8ce8cbb2545229d3f0fa92fca3a87, ff1dfc63922a48b680c11b10a5463875, 89cdce378ea04967a08cabff0a4da43c, health-step-1011

#### Execution

Input delivery was generally reliable: 252 completed and 1 unverified step; no validation or execution failures. Effective-looking pattern: a move that demonstrably collects a battery can replenish the move budget, but action-level causality is not generally assessable. Ineffective-looking pattern: repeated directional moves and reversals while nutrients and floor stayed unchanged; some confirmed strategic moves cost battery without recorded score/resource benefit (e.g. move_up). Large moves can spend much of the battery budget. Avoid interpreting pixel changes alone as proof of progress.
Evidence: 06b53043929647e981bcb75d941f1ff9, 82f557a31e804d84be4523475dc6d28e, gga-1:blarglike:5500, gga-1:blarglike:5992, step_status_counts

#### Strategic LLM

The strategic agent correctly repeated the objective formula and emphasized nutrient collection, battery conservation, and reaching stairs. But recommendations were often generic or internally conflicting (collect batteries first versus descend; collect nutrients versus move to stairs), with poor follow-through: the run remained floor 1 and nutrient count 1. Recommendations were slow: source-to-execution median 13.45 s, p95 18.53 s, against a 10 s expected request interval; 43 delayed requests and one unanswered. Exact strategic causal contribution is uncertain because no outcomes were assessed.
Evidence: 6b0befeb68734205879b94e3a5b62b02, d672a79954b743e98962d071b8352852, e3f3bd03781b4e95a9459e38fbe91fd9, recommendation_freshness_metrics, strategic_llm

#### OCR

OCR extracted HUD indicators repeatedly, including floor/score and battery/nutrient readings, but 6,339 recognized message regions remained unclassified for strategic relevance; no failure messages were detected. Symbol identification was unreliable in the supplied samples: strategic findings disagreed on player/item identity and locations. Screenshots show a compact dungeon map, but exact tile/item interpretation remains uncertain.
Evidence: gga-1:blarglike:2524, gga-1:blarglike:3168, gga-1:blarglike:5992, gameplay_failure_metrics, gga-1:blarglike:2652

#### Memory

Potentially useful retained memory: score is floor × nutrients, each move costs battery, and flowers/stairs/battery are strategic targets. However, findings did not reliably retain a stable player position or item map across updates; some reports conflict or appear stale, and one late finding reverts to vague observations despite earlier HUD values. Memory usefulness is therefore mixed; persistence quality is uncertain beyond sampled responses.
Evidence: 6b0befeb68734205879b94e3a5b62b02, cdc62947bb2a40d6bf9af52e2ee6f228, 6af1a02dfdf74b189e76ec25089ff0ca, fb08e1092ecd4a749de1d42e7a187736, gga-1:blarglike:5992

#### Prioritized recommendations

1. Replace wandering with a verified tile-level plan: identify player, items, and stairs; route to a nearby nutrient (then stairs) using shortest paths, and update the map only after observed position/resource changes. Treat battery pickups as budget-extending opportunities, not a default detour. (evidence: health-step-1011, gga-1:blarglike:5500, gga-1:blarglike:5992, gameplay_outcome_metrics)
2. Add closed-loop action verification and stop/replan on no progress: compare HUD battery/nutrients/floor and player position after each move; avoid repeating directions or reversing without a target. Current outcome labeling is absent despite broad trace coverage. (evidence: gameplay_outcome_metrics, repeated_action_candidates_requiring_visual_result_check, gga-1:blarglike:5992)
3. Reduce strategic latency and stale-plan execution: shorten or batch requests where safe, and reject recommendations whose source state is no longer current; target the 13.45 s median source-to-execution delay. (evidence: recommendation_freshness_metrics, delayed_requests, strategic_llm)
4. Improve OCR/state grounding for map symbols and distinguish player, flowers, batteries, and stairs before issuing spatial advice; keep HUD readings authoritative when parsed confidently. (evidence: gga-1:blarglike:2524, gga-1:blarglike:3168, gga-1:blarglike:2652, gameplay_failure_metrics)
5. Preserve and reuse only stable strategic memory (score rule, move cost, confirmed control behavior); replace uncertain coordinates with fresh observations rather than carrying stale item maps across long action sequences. (evidence: 6b0befeb68734205879b94e3a5b62b02, cdc62947bb2a40d6bf9af52e2ee6f228, ad60d5d47b1048a48bf7ca43d8535d6b)

### cavebots

**Status:** complete

#### Gameplay

Poor outcome: best battle lasted 222 s (normalized 0.37); after defeat the restarted battle reached only 67 s by the 300 s trace end. The agent spent most of the run trying to excavate/move around the boundary without establishing resource income or a clear defensive setup. This conclusion is grounded in score progression and repeated OCR/tooltips, not inferred from pixel changes.
Evidence: gga-1:cavebots:4552, gga-1:cavebots:5980, gga-1:cavebots:1828, gga-1:cavebots:3392

#### Recovery

One restart was confirmed, taking about 6.9 s. It did not improve the best score: the first battle reached 222 s, then the second started over and reached 67 s by trace end. Fast recovery is adequate, but restart execution alone did not translate into a stronger second battle.
Evidence: dfaf2d1017274c75a93e01bdc1340368, health-step-781, health-step-816, stop-final

#### Execution

No script validation or execution failures were counted; physical execution was generally confirmed. However, confirmed input often did not achieve the intended game action: repeated clicks/movement were followed by 'can't dig here', 'Unreachable block', and an indestructible-boundary tooltip. Several repeated-action clusters and the long run of right-clicks warrant visual review; pixel changes alone do not establish effectiveness. There were 231 completed verified steps, but gameplay outcomes were not formally assessed (0/226).
Evidence: 002c311d61eb47948f69b6abd24179dc, 188ca18079d34c7ba69b2edb431919b1, gga-1:cavebots:1828, gga-1:cavebots:5980

#### Strategic LLM

The strategic model correctly identified the goal of gaining resources and building generators/turrets/factories, but its recommendations were weakly grounded and often stale: source-to-execution median was 9.57 s, with 12 stale and 32 uncertain spatial recommendations. It repeatedly proposed digging at guessed coordinates despite failure feedback, and proposed buildings while Iron/Stone remained at zero. Thus strategic contribution is uncertain; execution traces show no verified resource gain or confirmed successful building, while battle one still lasted 222 s for unknown reasons.
Evidence: gga-1:cavebots:4552, gga-1:cavebots:5980, gga-1:cavebots:272, gga-1:cavebots:1648, gga-1:cavebots:4016, gga-1:cavebots:5936

#### OCR

OCR exposed valuable actionable feedback—'can't dig here', 'Unreachable block', 'Outer block (indestructible)', and 'Forest area >> RMB to move here'—but all 4,653 recognized regions remained unclassified for strategic use. This is a major feedback-loop gap. OCR also consistently showed Iron/Stone at zero; some readings are partial/noisy, so exact text should be corroborated where possible.
Evidence: gga-1:cavebots:1828, gga-1:cavebots:5980, gga-1:cavebots:3052, gga-1:cavebots:272, gga-1:cavebots:1648

#### Memory

Persistent strategic memory retained useful rules: dig only reachable blocks adjacent to open space, use right-click to move the Core, and pursue resource/building progression. But the same failed-coordinate assumptions and stale spatial claims recurred across later findings, so retention did not reliably update behavior after repeated failure. The provided memory samples do not prove whether any particular recommendation improved score.
Evidence: gga-1:cavebots:196, gga-1:cavebots:492, gga-1:cavebots:1616, gga-1:cavebots:5980

#### Prioritized recommendations

1. Make failure feedback a hard strategy interrupt: parse 'can't dig here', 'Unreachable block', and 'indestructible' into distinct state, blacklist that target, then re-localize the Core and candidate adjacent dig tiles from a fresh screenshot before retrying. Stop repeating nearby coordinates without new evidence. (evidence: gga-1:cavebots:1828, gga-1:cavebots:1928, gga-1:cavebots:5980, gga-1:cavebots:4712)
2. Adopt an early economic/defense milestone plan and verify each build/resource result before advancing: secure required resources, build generators, then prioritize turrets against eastern attackers. Do not assume a build key succeeded; confirm its structure/resource state. (evidence: gga-1:cavebots:272, gga-1:cavebots:4016, gga-1:cavebots:3392, gga-1:cavebots:4552)
3. Reduce strategic latency and spatial staleness by using shorter, state-conditioned action batches and requesting current observations before coordinate-sensitive actions; current median source-to-execution delay is about 9.6 s and 12 spatial recommendations were stale. (evidence: gga-1:cavebots:196, gga-1:cavebots:3704, gga-1:cavebots:5980)
4. Audit the restart policy: after the 222 s defeat, quickly assess whether the second attempt can materially improve; avoid repeating the same exploration pattern when the new battle reset and only 67 s remained at trace end. (evidence: gga-1:cavebots:4552, health-step-816, stop-final)

### off_line

**Status:** complete

#### Gameplay

Score was weak (raw 56; normalized 0.105) and unstable across repeated short lives. The agent often steered off the center green line; the sampled late-game screen shows the player on the line amid nearby orange hazards, while a later screen is a death/menu state. Only a small subset of actions has attributable score deltas, so most action effectiveness remains unknown. [Evidence: benchmark score, score progression, representative screenshots, gameplay outcome metrics]
Evidence: gga-1:off_line:3896, gga-1:off_line:4872, gga-1:off_line:5988, health-step-916, health-step-1056

#### Recovery

Initial start was confirmed in about 0.93 s. There were 23 restart attempts, averaging 4.79 s; 24 of 25 total start/restart attempts were confirmed and one late restart remained unconfirmed. Repeated deaths/restarts consumed substantial time, although the trace does not establish their precise cause. [Evidence: start_restart_metrics, latest_state]
Evidence: 09810c0832f64d62af04f3046ca61e8e, 0199d407273141a6a883425bb91e43e7, d7dc1277799645a18ae5ed9f6998930c

#### Execution

Execution infrastructure was reliable: 367 steps completed with no validation or execution failures. Repeated long runs of ArrowUp and repeated directional chunks occurred, but outcome coverage is incomplete (0/246 eligible actions assessed); causality or reliable effective/ineffective patterns cannot be established. Recorded score deltas include +7/+8 for some ArrowUp actions, +7 for a short right action, and a −58 for a 200 ms ArrowUp action, but attribution is not sufficient to claim those inputs caused the changes. [Evidence: script_execution, input_activity, gameplay_outcome_metrics, execution records]
Evidence: 0032ff6db1b1481686006d97c9350ba7, 22198ff271434058b8a202085fc061b2, b9e43abf977c4075ba00d860dec2a113, 89fcc64528b4415f81fae623fec28c72

#### Strategic LLM

The strategic model returned 23 responses from 39 requests, with one unanswered request and 13 delayed requests; mean response latency was 2.76 s. Recommendations generally repeated the right broad objective (stay on the line, avoid orange hazards, pursue blue healing squares) but supplied inconsistent positional readings and often generic direction-only scripts. Some source screenshots were unavailable, and recommendation-to-execution delays reached 7.60 s; with actions/outcomes largely unassessed, their contribution to score is uncertain. [Evidence: strategic_llm, recommendation_freshness_metrics, strategic_requests, strategic_memory]
Evidence: 178411d8039e493f8e0b0ee70799dc78, 25949c3a87374fe18da753f296bdf436, fd1148a85e9944b1b9e10235ae2715b0

#### OCR

OCR repeatedly captured actionable rules: score is time on the green line, blue squares heal, and orange squares drain health quickly. No explicit failure messages were detected, and 4,669 recognized OCR regions remained awaiting strategic assessment. [Evidence: gameplay_failure_metrics, representative OCR observations]
Evidence: gga-1:off_line:148, gga-1:off_line:300, gga-1:off_line:5988

#### Memory

Retained findings correctly preserved the core mechanics and short corrective movement idea. However, memory repeatedly carried stale or contradictory player positions and scores (for example, score 15 persisted into a later finding despite subsequent higher scores), and did not demonstrate validated action-outcome learning. [Evidence: strategic_memory]
Evidence: 178411d8039e493f8e0b0ee70799dc78, f7109a3334a04089bb91583fbd78308e, 25949c3a87374fe18e9f91aab2281edc

#### Prioritized recommendations

1. Replace open-loop directional bursts with frequent visual checks and small corrections that explicitly keep the player aligned to the green line; first validate action-to-score/position outcomes before treating any direction as effective. (evidence: gga-1:off_line:3896, gga-1:off_line:4872, input_activity, gameplay_outcome_metrics)
2. Reduce avoidable death/restart cycles by detecting the menu/death state and restarting promptly, then re-entering play with a deliberate line-following action; avoid spending late-run time on unconfirmed recovery attempts. (evidence: start_restart_metrics, gga-1:off_line:5988, latest_state)
3. Make strategic findings observation-specific: refresh score/player/hazard locations each request, avoid relying on unavailable screenshots, and prioritize timely local dodge advice over generic scripts that arrive several seconds later. (evidence: strategic_memory, recommendation_freshness_metrics, strategic_llm)
4. Assess the high-volume unclassified OCR/rule text and expand action outcome measurement, especially health and before/after position, so hazards, healing pickups, and effective steering can be learned rather than guessed. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, gga-1:off_line:148)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Gameplay outcome attribution is effectively absent across all four games (0 assessed outcomes in each); score changes, resource changes, and pixel changes cannot reliably validate individual actions. Instrument before/after state and explicit outcomes rather than using pixel change as a proxy.
- OCR produces thousands of recognized regions per game, yet none are strategically classified; actionable HUD/rule/error text is therefore not reaching the controller. Add game-aware parsing and confidence checks.
- Strategic recommendations are often late relative to the 10-second cadence (roughly 8–13.5 s source-to-execution medians where measured), and can be stale or based on unavailable screenshots. Gate spatial actions on current observations and shorten the decision loop.
- Script registration proliferates near-duplicate, often one-off scripts (e.g. 148/127 proposed/registered in asteroid_capitalist; 174/167 in cavebots). Consolidate by parameterizing action primitives and preserving only validated variants.
- Execution accounting can overstate usable control: asteroid actions requested for seconds were sometimes run for only 0.2 s and left pending/unconfirmed; off_line also ended with an unconfirmed restart. Confirm completion and report actual duration before chaining actions.

### Game-specific problems

- asteroid_capitalist: normalized score 0.066; score repeatedly reset after peaks ($380, $300, $250, $220), and the run ended at $60. Fixed-position fire dominates; precise cause of resets is unknown. [score_progression, benchmark_score.normalized_score, executions]
- blarglike: normalized score 0; score remained 1 and the run ended on Floor 1 with 1 nutrient. Direction changes/reversals did not yield evidenced descent or resource progress; map localization and battery budgeting are key unresolved issues. [benchmark_score.normalized_score, gga-1:blarglike:5992, gga-1:blarglike:5500]
- cavebots: normalized score 0.37; the first battle reached 222 s, then the restarted battle only 67 s by trace end. Repeated digging persisted despite 'can't dig' feedback; no verified resource/build progression is evidenced. [benchmark_score.normalized_score, health-step-781, stop-final, gga-1:cavebots:1828]
- off_line: normalized score 0.105; frequent restarts (23) and highly variable scores indicate short survival runs. Controller has the correct rule but fails to maintain alignment to the green line; exact action causality remains unproven. [benchmark_score.normalized_score, start_restart_metrics, gga-1:off_line:300, score_progression]

### Transferable gameplay knowledge

- Use deterministic score, lifecycle, and resource indicators as primary state; sampled OCR score readings are noisy and pixel movement alone is not evidence of progress. [benchmark_score.scoring_records, gga-1:asteroid_capitalist:5992, gga-1:blarglike:5992]
- Keep actions short and state-conditioned when targets or hazards move; verify expected state change immediately, then continue, stop, or replan. This is especially important where action outcomes are unassessed and recommendations can be stale. [recommendation_freshness_metrics, gameplay_outcome_metrics]
- Retain only stable game rules: blarglike score depends on floor and nutrients and movement spends battery; off_line rewards time on the green line and orange hazards drain health; cavebots digging requires reachable targets and resource prerequisites. [gga-1:blarglike:2524, gga-1:off_line:1732, gga-1:cavebots:1828, gga-1:cavebots:272]
- Treat explicit failure/tooltips as hard replanning signals and avoid repeating the same target/action without fresh evidence. Cavebots provides direct examples of failed or unreachable digging. [gga-1:cavebots:1828, gga-1:cavebots:5980]

### Script consolidation decisions

- Blarglike/off_line: merge direction-and-duration variants into four parameterized cardinal movement primitives; keep distinct duration profiles only if controlled tests show different movement granularity or survival benefit. Retire duplicated numbered/hash-suffixed variants.
- Cavebots: replace coordinate-named dig/move/build variants with a small set of state-validated primitives (move Core, dig adjacent reachable tile, build by type); do not promote one-off coordinate scripts absent verified resource/build outcomes.
- Asteroid_capitalist: collapse aim/fire scripts into a target-coordinate primitive and movement-plus-fire into directional variants. Remove fixed-position click loops as defaults; retain only verified aim/movement combinations.
- Across games: consolidate only after measuring outcomes; current selected-counts and successful physical execution establish usage/delivery, not gameplay effectiveness.

### Prioritized recommendations

- P1 — Add outcome instrumentation and closed-loop verification across all games: capture score/resources/lifecycle and relevant position before/after each action; mark no-progress and failure-message outcomes. This resolves the largest shared uncertainty and enables evidence-based script selection. [gameplay_outcome_metrics, measurement_coverage]
- P2 — Fix controller feedback and replanning: parse HUD, rules, and failure text; reject stale spatial advice; use fresh state before coordinate-sensitive actions. Highest game-specific payoff: blacklist failed cavebots tiles, map and route blarglike to nutrients/stairs, and keep off_line aligned to the green path. [gga-1:cavebots:1828, gga-1:blarglike:5992, gga-1:off_line:300, recommendation_freshness_metrics]
- P3 — Replace open-loop play patterns with verified objectives: asteroid aim at observed enemy clusters and check score/survival; cavebots achieve resource-to-generator/defense milestones; blarglike route nutrient then stairs while managing battery; off_line use short alignment corrections and hazard avoidance. [score_progression, gga-1:cavebots:272, gga-1:blarglike:5500, gga-1:off_line:3896]
- P4 — Enforce truthful action completion: resolve truncated/pending scripts and unconfirmed recovery before dependent actions; use short verified bursts when long holds are unsupported. [executions, script_execution_counts]
- P5 — Consolidate scripts and reduce strategic overhead after outcome tests; preserve variants only when they demonstrate repeatable score/resource gains. Do not prioritize latency reduction alone over fixing targeting, routing, and feedback, which are more directly tied to score. [script_changes, recommendation_freshness_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v3329-20261223_062932-gcastarter_r01_01_asteroid_capitalist

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 7475; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 7475.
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

- Average findings length: 86.3 words across 27 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3329-20261223_062932-gcastarter_r01_02_blarglike

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 202 change(s) across Battery: 6 increased and 195 decreased; maximum values changed in 1 reading(s); 202 change(s) overlap verified script executions. Progress attribution: 0 passive, 198 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 6339; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 6339.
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

- Average findings length: 92.5 words across 39 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3329-20261223_062932-gcastarter_r01_03_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 28 change(s) across Energy: 28 increased and 0 decreased; maximum values changed in 0 reading(s); 28 change(s) overlap verified script executions. Progress attribution: 0 passive, 11 action-associated, and 17 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 4653; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4653.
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

- Average findings length: 99.4 words across 35 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3329-20261223_062932-gcastarter_r01_04_off_line

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 4669; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4669.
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

- Average findings length: 80.0 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 7.60s | 3.39s | 4.23s | 5 | 0 |
| blarglike | 2.78s | 13.38s | 11.26s | 5 | 0 |
| cavebots | N/A | 6.92s | 6.92s | 1 | 0 |
| off_line | 0.93s | 4.79s | 4.63s | 24 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 497 | 427 | 35 | 0 | 0 |
| blarglike | 523 | 395 | 780 | 0 | 0 |
| cavebots | 481 | 0 | 772 | 0 | 0 |
| off_line | 744 | 252 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/226 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/219 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/226 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/246 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 207/242 (85.5%) | 226/242 (93.4%) | 207/242 (85.5%) | 17/242 (7.0%) | 0/242 (0.0%) | 18/242 (7.4%) |
| blarglike | 242/244 (99.2%) | 219/244 (89.8%) | 189/244 (77.5%) | 0/244 (0.0%) | 213/244 (87.3%) | 39/244 (16.0%) |
| cavebots | 230/236 (97.5%) | 226/236 (95.8%) | 0/236 (0.0%) | 216/236 (91.5%) | 159/236 (67.4%) | 69/236 (29.2%) |
| off_line | 360/372 (96.8%) | 246/372 (66.1%) | 120/372 (32.3%) | 0/372 (0.0%) | 0/372 (0.0%) | 215/372 (57.8%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 226 | 0 | 0 | 0 | 0 | 0 | 0/226 |
| blarglike | 219 | 0 | 0 | 0 | 0 | 0 | 0/219 |
| cavebots | 226 | 0 | 0 | 0 | 0 | 0 | 0/226 |
| off_line | 246 | 0 | 0 | 0 | 0 | 0 | 0/246 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 178 | 8.89s / 9.59s | 4.65s / 9.78s | 13.45s / 18.53s | N/A |
| cavebots | 46 | 8.56s / 10.21s | 0.53s / 2.23s | 9.57s / 10.60s | N/A |
| off_line | 11 | 4.51s / 5.03s | 0.79s / 2.57s | 5.20s / 7.60s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 12 | 32 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0281 | 0.0322 | 0.0377 | 34 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0037 | 0.0055 | 0.0085 | 34 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0321 | 0.3819 | 0.4099 | 34 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0011 | 0.0049 | 497 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 30 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2939 | 0.6127 | 0.9078 | 497 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0035 | 0.2636 | 0.2865 | 34 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 5.0000 | 497 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0021 | 0.0149 | 497 |
| asteroid_capitalist | Strategic request interval (P09) | 10.1126 | 10.3788 | 15.5407 | 33 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.8458 | 8.7887 | 9.0363 | 33 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.9944 | 8.8190 | 9.4462 | 33 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 125.2072 | 161.0449 | 240.5746 | 981 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.8392 | 135.0709 | 240.5746 | 497 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 140.6251 | 168.1859 | 199.3184 | 484 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 29 | 29 |
| asteroid_capitalist | Delayed `ae647f4eff5b4628842859a363c1149c`: 15.541s vs 10.000s | N/A | N/A | P01=0.0249, P02=0.0036, P03=0.3819, P04=0.0002, P05=0.0000, P06=0.3183, P07=0.0005, P08=3.0000, P08_processing_duration=0.0003, P09=15.5407, P10=7.7090, P11=8.0909, P12=142.4882, P12_agent_process=100.7034, P12_ppocr_worker_process=142.4882 | 1 |
| asteroid_capitalist | Delayed `5ee37540c427432cb9d97b5324cca9f9`: 10.379s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0025, P03=0.4099, P04=0.0002, P05=0.0001, P06=0.3866, P07=0.0005, P08=1.0000, P08_processing_duration=0.0004, P09=10.3788, P10=9.0363, P11=9.4462, P12=144.4869, P12_agent_process=123.4186, P12_ppocr_worker_process=144.4869 | 1 |
| asteroid_capitalist | Delayed `330ad7cce8ee46eda4e881717a1dbf4d`: 10.319s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0046, P03=0.0320, P04=0.0002, P05=0.0000, P06=0.3145, P07=0.2865, P08=0.0000, P08_processing_duration=0.0001, P09=10.3190, P10=7.7416, P11=7.7735, P12=152.2365, P12_agent_process=101.5297, P12_ppocr_worker_process=152.2365 | 1 |
| asteroid_capitalist | Delayed `ec4200530ac04b63918d82860fbdfe05`: 10.313s vs 10.000s | N/A | N/A | P01=0.0282, P02=0.0037, P03=0.3121, P04=0.0002, P05=0.0000, P06=0.2087, P07=0.0005, P08=4.0000, P08_processing_duration=0.0004, P09=10.3130, P10=7.7818, P11=8.0938, P12=163.0945, P12_agent_process=116.6966, P12_ppocr_worker_process=163.0945 | 1 |
| asteroid_capitalist | Delayed `8297057f411e4cda86ac01b45e976608`: 10.296s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0040, P03=0.0319, P04=0.0002, P05=0.0000, P06=0.2854, P07=0.2636, P08=3.0000, P08_processing_duration=0.0006, P09=10.2962, P10=7.9625, P11=7.9944, P12=186.9661, P12_agent_process=126.8528, P12_ppocr_worker_process=186.9661 | 1 |
| asteroid_capitalist | Delayed `a8ded309aaa948408bb7af0d14ab8d74`: 10.228s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0042, P03=0.0312, P04=0.0002, P05=0.0000, P06=0.3378, P07=0.1961, P08=2.0000, P08_processing_duration=0.0017, P09=10.2278, P10=7.8444, P11=7.8757, P12=156.4779, P12_agent_process=100.2350, P12_ppocr_worker_process=156.4779 | 1 |
| asteroid_capitalist | Delayed `c9aea84c4a714c27a04a3d59d531ebca`: 10.215s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0040, P03=0.0357, P04=0.0004, P05=0.0000, P06=0.1957, P07=0.1782, P08=2.0000, P08_processing_duration=0.0010, P09=10.2146, P10=6.3157, P11=6.3514, P12=127.8884, P12_agent_process=101.2540, P12_ppocr_worker_process=127.8884 | 1 |
| asteroid_capitalist | Delayed `5c684e1ab31c497584b21a0ec7045e52`: 10.201s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0045, P03=0.0357, P04=0.0004, P05=0.0001, P06=0.2296, P07=0.1644, P08=4.0000, P08_processing_duration=0.0015, P09=10.2006, P10=7.9338, P11=7.9695, P12=137.5602, P12_agent_process=101.3275, P12_ppocr_worker_process=137.5602 | 1 |
| asteroid_capitalist | Delayed `f7ae75a8f25946dcbff2dfa5b7f3f9a2`: 10.193s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0048, P03=0.0357, P04=0.0002, P05=0.0000, P06=0.3503, P07=0.1561, P08=3.0000, P08_processing_duration=0.0001, P09=10.1926, P10=7.9940, P11=8.0296, P12=175.6733, P12_agent_process=129.1863, P12_ppocr_worker_process=175.6733 | 1 |
| asteroid_capitalist | Delayed `1847a855895a43989d8a08d160aadfc5`: 10.171s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0032, P03=0.0338, P04=0.0006, P05=0.0000, P06=0.1821, P07=0.1364, P08=3.0000, P08_processing_duration=0.0009, P09=10.1707, P10=8.3420, P11=8.3758, P12=142.0031, P12_agent_process=101.8573, P12_ppocr_worker_process=142.0031 | 1 |
| asteroid_capitalist | Delayed `bbda51e6ff974a8d8a9427c78c08e0d8`: 10.150s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0037, P03=0.0324, P04=0.0003, P05=0.0000, P06=0.1907, P07=0.1169, P08=1.0000, P08_processing_duration=0.0007, P09=10.1500, P10=8.0343, P11=8.0668, P12=147.8377, P12_agent_process=101.0482, P12_ppocr_worker_process=147.8377 | 1 |
| asteroid_capitalist | Delayed `165ec1923080491394f9d99290a05218`: 10.146s vs 10.000s | N/A | N/A | P01=0.0240, P02=0.0055, P03=0.0298, P04=0.0006, P06=0.2184, P07=0.1154, P08=5.0000, P08_processing_duration=0.0003, P09=10.1455, P10=8.4704, P11=8.5002, P12=142.8040, P12_agent_process=100.8305, P12_ppocr_worker_process=142.8040 | 1 |
| asteroid_capitalist | Delayed `6b60e41ccaa54ec5b54b71e4546e774f`: 10.123s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0002, P03=0.0317, P04=0.0000, P05=0.0000, P06=0.1855, P07=0.0000, P08=2.0000, P08_processing_duration=0.0001, P09=10.1227, P10=5.1363, P11=5.1679, P12=135.7263, P12_agent_process=99.6622, P12_ppocr_worker_process=135.7263 | 1 |
| asteroid_capitalist | Delayed `4bc722c87bc244929aae5c2ce893d23c`: 10.118s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0038, P03=0.0354, P04=0.0002, P05=0.0000, P06=0.2023, P07=0.0824, P08=4.0000, P08_processing_duration=0.0006, P09=10.1185, P10=7.8458, P11=7.8813, P12=144.8402, P12_agent_process=138.3419, P12_ppocr_worker_process=144.8402 | 1 |
| asteroid_capitalist | Delayed `b3e729836d9d4d76a936654917f28e4e`: 10.118s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0033, P03=0.0310, P04=0.0004, P05=0.0000, P06=0.2941, P07=0.0862, P08=4.0000, P08_processing_duration=0.0011, P09=10.1176, P10=8.3773, P11=8.4083, P12=133.0266, P12_agent_process=100.9554, P12_ppocr_worker_process=133.0266 | 1 |
| asteroid_capitalist | Delayed `6b72ef888b8c4be19e20764572e11c9b`: 10.113s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0041, P03=0.0366, P04=0.0003, P05=0.0000, P06=0.2353, P07=0.0759, P08=3.0000, P08_processing_duration=0.0006, P09=10.1130, P10=7.4100, P11=7.4465, P12=151.7153, P12_agent_process=100.4751, P12_ppocr_worker_process=151.7153 | 1 |
| asteroid_capitalist | Delayed `7c82c3ce0af949cea6fcb1c3d5cea61e`: 10.113s vs 10.000s | N/A | N/A | P01=0.0247, P02=0.0054, P03=0.0306, P04=0.0003, P06=0.4150, P07=0.0814, P08=4.0000, P08_processing_duration=0.0008, P09=10.1126, P10=8.0978, P11=8.1285, P12=159.8252, P12_agent_process=102.2446, P12_ppocr_worker_process=159.8252 | 1 |
| asteroid_capitalist | Delayed `39cf4e0358114e4fab3098da8db24c1e`: 10.044s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0085, P03=0.0347, P04=0.0002, P05=0.0000, P06=0.1577, P07=0.0084, P08=2.0000, P08_processing_duration=0.0009, P09=10.0443, P10=7.2430, P11=7.2777, P12=140.2946, P12_agent_process=100.9666, P12_ppocr_worker_process=140.2946 | 1 |
| asteroid_capitalist | Delayed `29262b9fe7bd497eb6e456ad8642f04d`: 10.038s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0034, P03=0.0333, P04=0.0003, P05=0.0000, P06=0.2978, P07=0.0042, P08=3.0000, P08_processing_duration=0.0006, P09=10.0380, P10=8.0291, P11=8.0623, P12=120.4153, P12_agent_process=99.9544, P12_ppocr_worker_process=120.4153 | 1 |
| asteroid_capitalist | Delayed `72e46fe81cbe4cdb828304f5f88786c0`: 10.037s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0029, P03=0.0333, P04=0.0003, P05=0.0000, P06=0.3013, P07=0.0028, P08=3.0000, P08_processing_duration=0.0007, P09=10.0368, P10=7.6998, P11=7.7330, P12=139.5777, P12_agent_process=128.8898, P12_ppocr_worker_process=139.5777 | 1 |
| asteroid_capitalist | Delayed `8127ee4f2e1d40c9bb33a4766aa07885`: 10.035s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0036, P03=0.0337, P04=0.0003, P06=0.2254, P07=0.0010, P08=3.0000, P08_processing_duration=0.0006, P09=10.0354, P12=129.0784, P12_agent_process=118.2472, P12_ppocr_worker_process=129.0784 | 1 |
| asteroid_capitalist | Delayed `33958b34971c42f38d78c18d275d7991`: 10.035s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0035, P03=0.0326, P04=0.0003, P05=0.0000, P06=0.2989, P07=0.0012, P08=2.0000, P08_processing_duration=0.0005, P09=10.0347, P10=8.3455, P11=8.3781, P12=178.9718, P12_agent_process=125.6763, P12_ppocr_worker_process=178.9718 | 1 |
| asteroid_capitalist | Delayed `67191a6ea0694ad0b8f3cc022a719728`: 10.034s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0040, P03=0.0323, P04=0.0003, P05=0.0000, P06=0.2366, P07=0.0007, P08=2.0000, P08_processing_duration=0.0005, P09=10.0337, P10=8.2156, P11=8.2479, P12=149.3597, P12_agent_process=100.8244, P12_ppocr_worker_process=149.3597 | 1 |
| asteroid_capitalist | Delayed `f76c85b70f994b4c8099a307cb78f236`: 10.033s vs 10.000s | N/A | N/A | P01=0.0255, P02=0.0046, P03=0.0304, P04=0.0003, P05=0.0000, P06=0.2802, P07=0.0016, P08=2.0000, P08_processing_duration=0.0004, P09=10.0325, P10=6.0290, P11=6.0595, P12=177.1794, P12_agent_process=100.2002, P12_ppocr_worker_process=177.1794 | 1 |
| asteroid_capitalist | Delayed `6f96d687856e45c599f2f86f9985fdd6`: 10.032s vs 10.000s | N/A | N/A | P01=0.0247, P02=0.0055, P03=0.0305, P04=0.0003, P05=0.0000, P06=0.1918, P07=0.0010, P08=2.0000, P08_processing_duration=0.0005, P09=10.0321, P10=7.7374, P11=7.7679, P12=150.5248, P12_agent_process=101.6411, P12_ppocr_worker_process=150.5248 | 1 |
| asteroid_capitalist | Delayed `440bb6bc76f94def988861e2b0b28b3f`: 10.032s vs 10.000s | N/A | N/A | P01=0.0250, P02=0.0051, P03=0.0304, P04=0.0003, P05=0.0000, P06=0.2157, P07=0.0012, P08=3.0000, P08_processing_duration=0.0002, P09=10.0321, P10=8.6514, P11=8.6817, P12=143.0883, P12_agent_process=123.8456, P12_ppocr_worker_process=143.0883 | 1 |
| asteroid_capitalist | Delayed `52006d62464f4f788e063f8eb4d8ced4`: 10.031s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0030, P03=0.0302, P04=0.0002, P05=0.0000, P06=0.2943, P07=0.0003, P08=2.0000, P08_processing_duration=0.0005, P09=10.0311, P10=8.7887, P11=8.8190, P12=131.6809, P12_agent_process=100.4066, P12_ppocr_worker_process=131.6809 | 1 |
| asteroid_capitalist | Delayed `19e05580c5304172bc9081626b4650f7`: 10.031s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0037, P03=0.0299, P04=0.0003, P05=0.0000, P06=0.3761, P07=0.0003, P08=1.0000, P08_processing_duration=0.0005, P09=10.0308, P10=8.4841, P11=8.5140, P12=134.6835, P12_agent_process=111.6402, P12_ppocr_worker_process=134.6835 | 1 |
| asteroid_capitalist | Delayed `27c7fbcd68ad45058199dd3b479dd7ec`: 10.015s vs 10.000s | N/A | N/A | P01=0.0282, P02=0.0019, P03=0.0307, P04=0.0002, P05=0.0000, P06=0.1456, P07=0.0246, P08=1.0000, P08_processing_duration=0.0005, P09=10.0145, P10=5.8822, P11=5.9129, P12=153.8839, P12_agent_process=148.3784, P12_ppocr_worker_process=153.8839 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0325 | 0.0358 | 0.0376 | 52 |
| blarglike | Strategic prompt construction (P02) | 0.0034 | 0.0052 | 0.0059 | 52 |
| blarglike | Scheduled to inference submission (P03) | 0.0364 | 0.0410 | 0.0414 | 52 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0021 | 523 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0001 | 43 |
| blarglike | Gameplay callback duration (P06) | 0.5200 | 0.9097 | 1.0288 | 523 |
| blarglike | Event loop scheduling delay (P07) | 0.0017 | 6.5896 | 7.3795 | 52 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 5.0000 | 523 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0024 | 0.0043 | 523 |
| blarglike | Strategic request interval (P09) | 10.0389 | 10.4949 | 10.5198 | 51 |
| blarglike | Strategic inference duration (P10) | 7.4157 | 8.5835 | 8.8299 | 51 |
| blarglike | Total strategic request duration (P11) | 7.4565 | 8.6224 | 8.8647 | 51 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 136.8732 | 185.5360 | 360.2967 | 1034 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.2687 | 157.0175 | 203.9204 | 523 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.1226 | 190.8348 | 360.2967 | 511 |
| blarglike | Delayed strategic requests | N/A | N/A | 43 | 43 |
| blarglike | Delayed `45e5bcaaeb364a448b60a466714c5577`: 10.520s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0028, P03=0.0343, P04=0.0003, P05=0.0000, P06=0.5155, P07=0.4851, P08=3.0000, P08_processing_duration=0.0011, P09=10.5198, P10=7.3951, P11=7.4293, P12=149.3499, P12_agent_process=159.1041, P12_ppocr_worker_process=149.3499 | 1 |
| blarglike | Delayed `94546de97f1e488db18fda672666ee8f`: 10.510s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0041, P03=0.0392, P04=0.0002, P05=0.0000, P06=0.5279, P07=0.4699, P08=3.0000, P08_processing_duration=0.0013, P09=10.5097, P10=7.3857, P11=7.4249, P12=200.1345, P12_agent_process=100.1057, P12_ppocr_worker_process=200.1345 | 1 |
| blarglike | Delayed `bdc3a9b056304db98caa754f2b9fd6d6`: 10.495s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0037, P03=0.0365, P04=0.0003, P06=0.4829, P07=0.4580, P08=3.0000, P08_processing_duration=0.0004, P09=10.4949, P10=7.1128, P11=7.1493, P12=185.5360, P12_agent_process=109.7974, P12_ppocr_worker_process=185.5360 | 1 |
| blarglike | Delayed `929951b766e64938acb3282e48fbcab2`: 10.476s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0047, P03=0.0385, P04=0.0003, P05=0.0001, P06=0.5226, P07=0.4368, P08=3.0000, P08_processing_duration=0.0003, P09=10.4757, P10=8.2373, P11=8.2757, P12=156.4436, P12_agent_process=133.8842, P12_ppocr_worker_process=156.4436 | 1 |
| blarglike | Delayed `e402c776d95f469a93ff2cad4835ebd0`: 10.463s vs 10.000s | N/A | N/A | P01=0.0353, P02=0.0044, P03=0.0405, P04=0.0004, P06=0.5425, P07=0.4221, P08=3.0000, P08_processing_duration=0.0011, P09=10.4631, P10=6.7715, P11=6.8121, P12=168.7931, P12_agent_process=159.5113, P12_ppocr_worker_process=168.7931 | 1 |
| blarglike | Delayed `db5372069c084916b4fa9fa58ace23bc`: 10.446s vs 10.000s | N/A | N/A | P01=0.0355, P02=0.0032, P03=0.0390, P04=0.0002, P05=0.0000, P06=0.5179, P07=0.4067, P08=3.0000, P08_processing_duration=0.0013, P09=10.4459, P10=7.5653, P11=7.6042, P12=201.8492, P12_agent_process=100.0678, P12_ppocr_worker_process=201.8492 | 1 |
| blarglike | Delayed `b28e64f2efee4d308536937b289555a9`: 10.400s vs 10.000s | N/A | N/A | P01=0.0370, P02=0.0035, P03=0.0410, P04=0.0002, P05=0.0000, P06=0.5252, P07=0.3581, P08=3.0000, P08_processing_duration=0.0014, P09=10.3995, P10=7.0271, P11=7.0680, P12=211.8395, P12_agent_process=99.9545, P12_ppocr_worker_process=211.8395 | 1 |
| blarglike | Delayed `fe87598a4e0d49c491c0d1d968b9b352`: 10.384s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0045, P03=0.0374, P04=0.0003, P05=0.0000, P06=0.4960, P07=0.3455, P08=3.0000, P08_processing_duration=0.0001, P09=10.3835, P10=7.4382, P11=7.4756, P12=181.1732, P12_agent_process=100.0993, P12_ppocr_worker_process=181.1732 | 1 |
| blarglike | Delayed `7486fc71003c4889b6b78cae30c68f29`: 10.363s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0030, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.5545, P07=0.3275, P08=3.0000, P08_processing_duration=0.0016, P09=10.3634, P10=7.3921, P11=7.4274, P12=155.1261, P12_agent_process=100.7118, P12_ppocr_worker_process=155.1261 | 1 |
| blarglike | Delayed `95865aa5dd6744f4993421bc30c1f3dd`: 10.335s vs 10.000s | N/A | N/A | P01=0.0351, P02=0.0052, P03=0.0408, P04=0.0004, P05=0.0000, P06=0.5305, P07=0.2938, P08=3.0000, P08_processing_duration=0.0012, P09=10.3351, P10=7.4157, P11=7.4565, P12=208.9964, P12_agent_process=100.3344, P12_ppocr_worker_process=208.9964 | 1 |
| blarglike | Delayed `6ecb0cf3c5234392a385791cec4f64ae`: 10.309s vs 10.000s | N/A | N/A | P01=0.0326, P02=0.0050, P03=0.0378, P04=0.0002, P05=0.0000, P06=0.5335, P07=0.2702, P08=3.0000, P08_processing_duration=0.0003, P09=10.3086, P10=8.6011, P11=8.6389, P12=147.9793, P12_agent_process=100.1980, P12_ppocr_worker_process=147.9793 | 1 |
| blarglike | Delayed `0205edb1306247c69b28f8b57a070af9`: 10.286s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0043, P03=0.0386, P04=0.0003, P05=0.0000, P06=0.2541, P07=0.2467, P08=2.0000, P08_processing_duration=0.0011, P09=10.2859, P10=7.0863, P11=7.1249, P12=225.1821, P12_agent_process=100.3267, P12_ppocr_worker_process=225.1821 | 1 |
| blarglike | Delayed `a0ca9bdb3ff24f2592569483bf12f6d0`: 10.263s vs 10.000s | N/A | N/A | P01=0.0356, P02=0.0033, P03=0.0393, P04=0.0003, P05=0.0000, P06=0.5528, P07=0.2231, P08=3.0000, P08_processing_duration=0.0022, P09=10.2629, P10=7.7414, P11=7.7807, P12=177.8924, P12_agent_process=100.0697, P12_ppocr_worker_process=177.8924 | 1 |
| blarglike | Delayed `d672a79954b743e98962d071b8352852`: 10.227s vs 10.000s | N/A | N/A | P01=0.0353, P02=0.0056, P03=0.0414, P04=0.0004, P05=0.0000, P06=0.5099, P07=0.1846, P08=3.0000, P08_processing_duration=0.0002, P09=10.2265, P10=7.9324, P11=7.9738, P12=146.6020, P12_agent_process=101.0550, P12_ppocr_worker_process=146.6020 | 1 |
| blarglike | Delayed `72cd469424ef497e8c31eac0def3ee47`: 10.167s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0026, P03=0.0359, P04=0.0006, P05=0.0000, P06=0.5481, P07=0.1304, P08=3.0000, P08_processing_duration=0.0021, P09=10.1669, P10=7.9630, P11=7.9989, P12=144.4525, P12_agent_process=101.6058, P12_ppocr_worker_process=144.4525 | 1 |
| blarglike | Delayed `bcba323c332342e2a8147b4596f54abc`: 10.127s vs 10.000s | N/A | N/A | P01=0.0356, P02=0.0038, P03=0.0400, P04=0.0003, P05=0.0000, P06=0.5256, P07=0.0863, P08=3.0000, P08_processing_duration=0.0012, P09=10.1268, P10=7.4269, P11=7.4669, P12=170.8600, P12_agent_process=100.1101, P12_ppocr_worker_process=170.8600 | 1 |
| blarglike | Delayed `9fb52c4310a045f6aacd90242bcbdf4b`: 10.122s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0003, P03=0.0331, P04=0.0000, P06=0.1450, P07=0.0886, P08=2.0000, P08_processing_duration=0.0006, P09=10.1219, P10=4.5924, P11=4.6255, P12=166.1311, P12_agent_process=100.8733, P12_ppocr_worker_process=166.1311 | 1 |
| blarglike | Delayed `9967540a7396461b911ede30c1acfd96`: 10.120s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0040, P03=0.0377, P04=0.0009, P05=0.0000, P06=0.3984, P07=0.0812, P08=4.0000, P08_processing_duration=0.0006, P09=10.1202, P10=7.4574, P11=7.4951, P12=191.8850, P12_agent_process=101.7855, P12_ppocr_worker_process=191.8850 | 1 |
| blarglike | Delayed `f391b011fadf401591577219e3846eb6`: 10.117s vs 10.000s | N/A | N/A | P01=0.0323, P02=0.0035, P03=0.0361, P04=0.0002, P06=0.5469, P07=0.0802, P08=3.0000, P08_processing_duration=0.0003, P09=10.1167, P12=309.7772, P12_agent_process=99.9976, P12_ppocr_worker_process=309.7772 | 1 |
| blarglike | Delayed `ad60d5d47b1048a48bf7ca43d8535d6b`: 10.106s vs 10.000s | N/A | N/A | P01=0.0356, P02=0.0051, P03=0.0410, P04=0.0003, P05=0.0000, P06=0.5350, P07=0.0645, P08=3.0000, P08_processing_duration=0.0002, P09=10.1059, P10=7.7477, P11=7.7888, P12=185.4630, P12_agent_process=99.9475, P12_ppocr_worker_process=185.4630 | 1 |
| blarglike | Delayed `47c51e1d07f24be68d98d4d258707752`: 10.105s vs 10.000s | N/A | N/A | P01=0.0356, P02=0.0002, P03=0.0364, P04=0.0000, P06=0.1283, P07=0.0688, P08=2.0000, P08_processing_duration=0.0006, P09=10.1053, P10=4.5037, P11=4.5401, P12=360.2967, P12_agent_process=101.2341, P12_ppocr_worker_process=360.2967 | 1 |
| blarglike | Delayed `e0a445aba6d8486e98e67618f8cfb038`: 10.041s vs 10.000s | N/A | N/A | P01=0.0358, P02=0.0039, P03=0.0400, P04=0.0003, P05=0.0000, P06=0.5356, P07=0.0003, P08=3.0000, P08_processing_duration=0.0019, P09=10.0409, P10=7.9540, P11=7.9940, P12=160.8274, P12_agent_process=101.0257, P12_ppocr_worker_process=160.8274 | 1 |
| blarglike | Delayed `74dc7a146a8c44fdbd82dcd8f64c4d01`: 10.039s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0028, P03=0.0370, P04=0.0003, P05=0.0000, P06=0.5124, P07=0.0020, P08=3.0000, P08_processing_duration=0.0013, P09=10.0394, P10=7.5272, P11=7.5642, P12=159.2725, P12_agent_process=100.1873, P12_ppocr_worker_process=159.2725 | 1 |
| blarglike | Delayed `8a8c60546e7742d1b0942d6f359276e8`: 10.039s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0037, P03=0.0374, P04=0.0002, P05=0.0000, P06=0.4612, P07=0.0008, P08=3.0000, P08_processing_duration=0.0004, P09=10.0392, P10=8.2120, P11=8.2494, P12=159.2938, P12_agent_process=100.4352, P12_ppocr_worker_process=159.2938 | 1 |
| blarglike | Delayed `2c48f93cfd4f4d5f81e1350976f89af3`: 10.039s vs 10.000s | N/A | N/A | P01=0.0338, P02=0.0034, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.5654, P07=0.0011, P08=4.0000, P08_processing_duration=0.0013, P09=10.0391, P10=7.6412, P11=7.6788, P12=166.5476, P12_agent_process=103.0675, P12_ppocr_worker_process=166.5476 | 1 |
| blarglike | Delayed `e1ce84e976ca4dcab860e1f8862be466`: 10.039s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0059, P03=0.0378, P04=0.0003, P05=0.0000, P06=0.2141, P07=0.0006, P08=3.0000, P08_processing_duration=0.0013, P09=10.0389, P10=7.0302, P11=7.0680, P12=189.0203, P12_agent_process=100.5757, P12_ppocr_worker_process=189.0203 | 1 |
| blarglike | Delayed `42437d9094bc4d3d97432c41f767e2ee`: 10.039s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0044, P03=0.0370, P04=0.0003, P06=0.1710, P07=0.0009, P08=2.0000, P08_processing_duration=0.0009, P09=10.0386, P10=5.1684, P11=5.2054, P12=165.5092, P12_agent_process=100.7558, P12_ppocr_worker_process=165.5092 | 1 |
| blarglike | Delayed `47161771c4254eb28f5e79609719ca72`: 10.038s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0046, P03=0.0369, P04=0.0003, P06=0.1451, P07=0.0010, P08=3.0000, P08_processing_duration=0.0001, P09=10.0383, P10=5.2582, P11=5.2951, P12=162.9131, P12_agent_process=127.5456, P12_ppocr_worker_process=162.9131 | 1 |
| blarglike | Delayed `8e09633967284dadb3be62f138289b34`: 10.038s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0030, P03=0.0367, P04=0.0004, P05=0.0000, P06=0.5047, P07=0.0011, P08=3.0000, P08_processing_duration=0.0013, P09=10.0382, P10=7.5118, P11=7.5484, P12=182.4730, P12_agent_process=100.2830, P12_ppocr_worker_process=182.4730 | 1 |
| blarglike | Delayed `ff010b27a1c8458e9560b08118f2b254`: 10.038s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0029, P03=0.0361, P04=0.0003, P05=0.0000, P06=0.5426, P07=0.0009, P08=3.0000, P08_processing_duration=0.0006, P09=10.0378, P10=7.3863, P11=7.4224, P12=170.6973, P12_agent_process=158.9932, P12_ppocr_worker_process=170.6973 | 1 |
| blarglike | Delayed `430fdd0210fd4c97bea76f300cda8a45`: 10.038s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0035, P03=0.0358, P04=0.0003, P05=0.0000, P06=0.5305, P07=0.0011, P08=3.0000, P08_processing_duration=0.0003, P09=10.0376, P10=7.5380, P11=7.5739, P12=174.9636, P12_agent_process=100.0645, P12_ppocr_worker_process=174.9636 | 1 |
| blarglike | Delayed `cdc62947bb2a40d6bf9af52e2ee6f228`: 10.037s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0028, P03=0.0354, P04=0.0004, P05=0.0000, P06=0.1218, P07=0.0007, P08=3.0000, P08_processing_duration=0.0001, P09=10.0370, P10=7.5796, P11=7.6150, P12=158.4742, P12_agent_process=101.3386, P12_ppocr_worker_process=158.4742 | 1 |
| blarglike | Delayed `846cc0b252f547b3aad685128feec015`: 10.037s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0042, P03=0.0363, P04=0.0003, P05=0.0000, P06=0.1713, P07=0.0002, P08=3.0000, P08_processing_duration=0.0011, P09=10.0370, P10=7.4537, P11=7.4900, P12=177.6960, P12_agent_process=101.3853, P12_ppocr_worker_process=177.6960 | 1 |
| blarglike | Delayed `84785ac2bb8f48eaae07926b09608648`: 10.037s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0024, P03=0.0352, P04=0.0002, P05=0.0000, P06=0.2164, P07=0.0013, P08=3.0000, P08_processing_duration=0.0014, P09=10.0368, P10=8.0894, P11=8.1245, P12=169.7124, P12_agent_process=121.9747, P12_ppocr_worker_process=169.7124 | 1 |
| blarglike | Delayed `a3bc2b597664411a8b4e655f943193cd`: 10.036s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0032, P03=0.0352, P04=0.0003, P05=0.0000, P06=0.5828, P07=0.0005, P08=3.0000, P08_processing_duration=0.0005, P09=10.0361, P10=7.6791, P11=7.7142, P12=172.5347, P12_agent_process=115.7492, P12_ppocr_worker_process=172.5347 | 1 |
| blarglike | Delayed `0697bf135af24ce7bc9b65391841aa16`: 10.036s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0036, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.4837, P07=0.0002, P08=3.0000, P08_processing_duration=0.0007, P09=10.0357, P10=8.8299, P11=8.8647, P12=167.2743, P12_agent_process=101.3052, P12_ppocr_worker_process=167.2743 | 1 |
| blarglike | Delayed `88d36b12bc8c4068908669fb41bc9f20`: 10.036s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0034, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.1144, P07=0.0003, P08=3.0000, P08_processing_duration=0.0001, P09=10.0356, P10=8.0811, P11=8.1159, P12=163.8750, P12_agent_process=101.4140, P12_ppocr_worker_process=163.8750 | 1 |
| blarglike | Delayed `6928216283d544519d9eb8bff1cae17c`: 10.035s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0035, P03=0.0343, P04=0.0003, P05=0.0000, P06=0.5331, P07=0.0006, P08=3.0000, P08_processing_duration=0.0013, P09=10.0351, P10=6.4220, P11=6.4563, P12=171.7043, P12_agent_process=100.2586, P12_ppocr_worker_process=171.7043 | 1 |
| blarglike | Delayed `67b234fa54c141db9c8da8ce7cff5216`: 10.035s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0035, P03=0.0330, P04=0.0003, P05=0.0000, P06=0.5342, P07=0.0014, P08=3.0000, P08_processing_duration=0.0025, P09=10.0350, P10=5.5761, P11=5.6092, P12=175.6391, P12_agent_process=100.5772, P12_ppocr_worker_process=175.6391 | 1 |
| blarglike | Delayed `e3f3bd03781b4e95a9459e38fbe91fd9`: 10.035s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0038, P03=0.0340, P04=0.0003, P05=0.0000, P06=1.0288, P07=0.0004, P08=3.0000, P08_processing_duration=0.0001, P09=10.0350, P10=7.5294, P11=7.5634, P12=164.7125, P12_agent_process=108.0539, P12_ppocr_worker_process=164.7125 | 1 |
| blarglike | Delayed `90ac6540e40f4371bc2f4a3b4b5ef5b1`: 10.034s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0002, P03=0.0325, P04=0.0000, P06=0.2320, P07=0.0013, P08=2.0000, P08_processing_duration=0.0006, P09=10.0340, P10=4.5212, P11=4.5537, P12=188.9271, P12_agent_process=100.3827, P12_ppocr_worker_process=188.9271 | 1 |
| blarglike | Delayed `bda8bbc1d38f4400a613228a80e0a92d`: 10.034s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0030, P03=0.0327, P04=0.0004, P05=0.0000, P06=0.4815, P07=0.0008, P08=3.0000, P08_processing_duration=0.0021, P09=10.0337, P10=7.6102, P11=7.6429, P12=172.5055, P12_agent_process=100.4006, P12_ppocr_worker_process=172.5055 | 1 |
| blarglike | Delayed `6b0befeb68734205879b94e3a5b62b02`: 10.012s vs 10.000s | N/A | N/A | P01=0.0346, P02=0.0039, P03=0.0389, P04=0.0002, P05=0.0000, P06=0.0351, P07=0.0052, P08=2.0000, P08_processing_duration=0.0003, P09=10.0116, P10=8.5835, P11=8.6224, P12=178.9403, P12_agent_process=104.4886, P12_ppocr_worker_process=178.9403 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0298 | 0.0374 | 0.0374 | 38 |
| cavebots | Strategic prompt construction (P02) | 0.0063 | 0.0134 | 0.0151 | 38 |
| cavebots | Scheduled to inference submission (P03) | 0.0371 | 0.0481 | 0.1466 | 38 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0008 | 0.0029 | 0.0085 | 481 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 35 |
| cavebots | Gameplay callback duration (P06) | 0.3244 | 0.9062 | 1.5933 | 481 |
| cavebots | Event loop scheduling delay (P07) | 0.0743 | 0.5810 | 0.8996 | 38 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 481 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0021 | 0.0110 | 481 |
| cavebots | Strategic request interval (P09) | 10.1040 | 10.5991 | 10.6198 | 37 |
| cavebots | Strategic inference duration (P10) | 7.8978 | 9.3765 | 9.5537 | 37 |
| cavebots | Total strategic request duration (P11) | 7.9293 | 9.4246 | 9.7003 | 37 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 142.2943 | 178.5782 | 215.0327 | 940 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.7309 | 184.3858 | 204.3623 | 481 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 151.8618 | 177.0182 | 215.0327 | 459 |
| cavebots | Delayed strategic requests | N/A | N/A | 35 | 35 |
| cavebots | Delayed `4965c7b7285d48b5b7056faeb3fdcd0b`: 10.620s vs 10.000s | N/A | N/A | P01=0.0336, P02=0.0042, P03=0.0382, P04=0.0003, P05=0.0000, P06=0.5982, P07=0.5810, P08=2.0000, P08_processing_duration=0.0006, P09=10.6198, P10=7.4741, P11=7.5122, P12=144.0634, P12_agent_process=172.0807, P12_ppocr_worker_process=144.0634 | 1 |
| cavebots | Delayed `cd4d0b204ce7425f87fa7c5b4e1871cc`: 10.599s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0037, P03=0.0362, P04=0.0003, P05=0.0000, P06=0.5678, P07=0.5623, P08=1.0000, P08_processing_duration=0.0003, P09=10.5991, P10=8.2284, P11=8.2646, P12=215.0327, P12_agent_process=103.7263, P12_ppocr_worker_process=215.0327 | 1 |
| cavebots | Delayed `64d453213cc24631924e5c813c25339e`: 10.579s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0053, P03=0.0339, P04=0.0004, P05=0.0000, P06=0.5556, P07=0.5442, P08=1.0000, P08_processing_duration=0.0007, P09=10.5787, P10=8.5154, P11=8.5493, P12=162.2427, P12_agent_process=166.4200, P12_ppocr_worker_process=162.2427 | 1 |
| cavebots | Delayed `953216ae8fd04c9a95330050a25151bf`: 10.506s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0037, P03=0.0344, P04=0.0002, P05=0.0000, P06=0.5018, P07=0.4709, P08=1.0000, P08_processing_duration=0.0003, P09=10.5058, P10=7.2336, P11=7.2680, P12=170.3398, P12_agent_process=117.8549, P12_ppocr_worker_process=170.3398 | 1 |
| cavebots | Delayed `c7d009cd1df042d7b939314715e44d09`: 10.494s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0063, P03=0.0371, P04=0.0004, P05=0.0000, P06=0.5701, P07=0.4566, P08=3.0000, P08_processing_duration=0.0004, P09=10.4943, P10=7.4919, P11=7.5291, P12=143.9990, P12_agent_process=163.6396, P12_ppocr_worker_process=143.9990 | 1 |
| cavebots | Delayed `c098fc18b96049a280cd5bdb49cc9228`: 10.459s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0073, P03=0.0387, P04=0.0002, P05=0.0000, P06=0.5565, P07=0.4193, P08=3.0000, P08_processing_duration=0.0007, P09=10.4588, P10=7.8250, P11=7.8637, P12=142.0430, P12_agent_process=162.8483, P12_ppocr_worker_process=142.0430 | 1 |
| cavebots | Delayed `781eb0052b0143069fb9eb5a6096b387`: 10.446s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0077, P03=0.0359, P04=0.0004, P06=0.6523, P07=0.4083, P08=2.0000, P08_processing_duration=0.0008, P09=10.4464, P12=162.9169, P12_agent_process=128.2536, P12_ppocr_worker_process=162.9169 | 1 |
| cavebots | Delayed `ce87b2508d0146b8b840c304e54568a4`: 10.356s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0087, P03=0.0372, P04=0.0013, P05=0.0000, P06=0.6541, P07=0.3181, P08=4.0000, P08_processing_duration=0.0008, P09=10.3557, P10=9.2200, P11=9.2572, P12=145.1376, P12_agent_process=119.0565, P12_ppocr_worker_process=145.1376 | 1 |
| cavebots | Delayed `85133e0f30b840419467a565d0abe36f`: 10.350s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0089, P03=0.0378, P04=0.0013, P05=0.0000, P06=0.5455, P07=0.3114, P08=2.0000, P08_processing_duration=0.0006, P09=10.3498, P10=8.3888, P11=8.4266, P12=144.7719, P12_agent_process=102.4122, P12_ppocr_worker_process=144.7719 | 1 |
| cavebots | Delayed `cb8176310fe64798a3c120c2871ba313`: 10.329s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0064, P03=0.0403, P04=0.0013, P05=0.0000, P06=0.5812, P07=0.2877, P08=2.0000, P08_processing_duration=0.0007, P09=10.3285, P10=9.2278, P11=9.2681, P12=132.8528, P12_agent_process=102.7508, P12_ppocr_worker_process=132.8528 | 1 |
| cavebots | Delayed `37f581909e7d453299208fb7b9d370b2`: 10.302s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0051, P03=0.0346, P04=0.0013, P05=0.0000, P06=0.4934, P07=0.2671, P08=3.0000, P08_processing_duration=0.0002, P09=10.3023, P10=8.2153, P11=8.2499, P12=133.2838, P12_agent_process=179.6449, P12_ppocr_worker_process=133.2838 | 1 |
| cavebots | Delayed `0089dc5cdcb4445580543142ec62fe3e`: 10.300s vs 10.000s | N/A | N/A | P01=0.0330, P02=0.0063, P03=0.0399, P04=0.0014, P05=0.0000, P06=0.5719, P07=0.2599, P08=2.0000, P08_processing_duration=0.0009, P09=10.3005, P10=8.1657, P11=8.2056, P12=137.1182, P12_agent_process=102.3520, P12_ppocr_worker_process=137.1182 | 1 |
| cavebots | Delayed `b0c89ae516a24a508178937f40d62874`: 10.238s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0067, P03=0.0418, P04=0.0003, P05=0.0000, P06=0.5515, P07=0.1956, P08=1.0000, P08_processing_duration=0.0008, P09=10.2380, P10=6.6008, P11=6.6426, P12=187.0966, P12_agent_process=117.1154, P12_ppocr_worker_process=187.0966 | 1 |
| cavebots | Delayed `c528be19076d4261b14000489b24201a`: 10.235s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0042, P03=0.0348, P04=0.0004, P05=0.0000, P06=0.5255, P07=0.1995, P08=1.0000, P08_processing_duration=0.0002, P09=10.2348, P10=7.8490, P11=7.8838, P12=156.2410, P12_agent_process=103.6125, P12_ppocr_worker_process=156.2410 | 1 |
| cavebots | Delayed `7abe7a21d3ee4589809d1df8957f74de`: 10.200s vs 10.000s | N/A | N/A | P01=0.0374, P02=0.0098, P03=0.0481, P04=0.0006, P05=0.0000, P06=0.5693, P07=0.1506, P08=1.0000, P08_processing_duration=0.0018, P09=10.1996, P10=9.3765, P11=9.4246, P12=184.8571, P12_agent_process=103.3946, P12_ppocr_worker_process=184.8571 | 1 |
| cavebots | Delayed `2bc2a1bf0a144f1e901db7b01b20f9f9`: 10.148s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0124, P03=0.1466, P04=0.0014, P06=0.1529, P07=0.0009, P08=1.0000, P08_processing_duration=0.0013, P09=10.1480, P10=9.5537, P11=9.7003, P12=159.0319, P12_agent_process=158.3475, P12_ppocr_worker_process=159.0319 | 1 |
| cavebots | Delayed `6d2b08c5e1004add944ffbd9bd52c161`: 10.137s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0043, P03=0.0326, P04=0.0039, P05=0.0000, P06=0.1400, P07=0.1033, P08=2.0000, P08_processing_duration=0.0012, P09=10.1368, P10=7.7792, P11=7.8118, P12=207.1293, P12_agent_process=100.1273, P12_ppocr_worker_process=207.1293 | 1 |
| cavebots | Delayed `525902ffc7d14856ac6975e8eeb3b35f`: 10.121s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0115, P03=0.0405, P04=0.0003, P05=0.0000, P06=0.4886, P07=0.0802, P08=3.0000, P08_processing_duration=0.0009, P09=10.1212, P10=7.3939, P11=7.4344, P12=155.2598, P12_agent_process=103.7285, P12_ppocr_worker_process=155.2598 | 1 |
| cavebots | Delayed `32453592795c42498238244d77dd03e6`: 10.104s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0064, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.4407, P07=0.0684, P08=3.0000, P08_processing_duration=0.0007, P09=10.1040, P10=8.9919, P11=9.0269, P12=176.1056, P12_agent_process=104.8552, P12_ppocr_worker_process=176.1056 | 1 |
| cavebots | Delayed `a9e61607ae61450eb81c4e80b71470f8`: 10.060s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0151, P03=0.0441, P04=0.0014, P05=0.0000, P06=0.5840, P07=0.0158, P08=3.0000, P08_processing_duration=0.0006, P09=10.0605, P10=9.2302, P11=9.2744, P12=165.1302, P12_agent_process=115.3288, P12_ppocr_worker_process=165.1302 | 1 |
| cavebots | Delayed `ee140f6d9ef84e4d988a761b5cc3df81`: 10.060s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0065, P03=0.0372, P04=0.0003, P05=0.0000, P06=0.1054, P07=0.0218, P08=2.0000, P08_processing_duration=0.0005, P09=10.0596, P10=7.5907, P11=7.6279, P12=187.0463, P12_agent_process=199.8293, P12_ppocr_worker_process=187.0463 | 1 |
| cavebots | Delayed `95593dfc50564141b8f53d42d2720f06`: 10.055s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0044, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.1267, P07=0.0197, P08=3.0000, P08_processing_duration=0.0008, P09=10.0549, P10=8.1209, P11=8.1555, P12=160.0740, P12_agent_process=105.6622, P12_ppocr_worker_process=160.0740 | 1 |
| cavebots | Delayed `8d0ae4065e094e46b068b07b7c599203`: 10.053s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0114, P03=0.0423, P04=0.0004, P05=0.0001, P06=0.5738, P07=0.0103, P08=2.0000, P08_processing_duration=0.0007, P09=10.0533, P10=9.3012, P11=9.3436, P12=171.4397, P12_agent_process=116.2857, P12_ppocr_worker_process=171.4397 | 1 |
| cavebots | Delayed `4773df3992c94a3fbecaf2baced96e15`: 10.045s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0134, P03=0.0444, P04=0.0017, P05=0.0000, P06=0.5904, P07=0.0003, P08=2.0000, P08_processing_duration=0.0008, P09=10.0452, P10=8.1901, P11=8.2344, P12=155.5237, P12_agent_process=162.0385, P12_ppocr_worker_process=155.5237 | 1 |
| cavebots | Delayed `3016935f8fa54c71990690eae2f55771`: 10.041s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0075, P03=0.0398, P04=0.0003, P05=0.0000, P06=0.5426, P07=0.0007, P08=3.0000, P08_processing_duration=0.0007, P09=10.0410, P10=8.3346, P11=8.3744, P12=156.8674, P12_agent_process=164.6192, P12_ppocr_worker_process=156.8674 | 1 |
| cavebots | Delayed `d6090292453a4bbb8fa26746fddb1857`: 10.040s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0045, P03=0.0385, P04=0.0003, P05=0.0000, P06=0.5840, P07=0.0011, P08=3.0000, P08_processing_duration=0.0005, P09=10.0401, P10=8.1436, P11=8.1821, P12=165.0070, P12_agent_process=116.7572, P12_ppocr_worker_process=165.0070 | 1 |
| cavebots | Delayed `684a34cafdb5441f94b1708dc7b5a082`: 10.039s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0080, P03=0.0373, P04=0.0003, P05=0.0000, P06=0.5513, P07=0.0013, P08=1.0000, P08_processing_duration=0.0004, P09=10.0390, P10=7.2515, P11=7.2888, P12=214.8603, P12_agent_process=116.5146, P12_ppocr_worker_process=214.8603 | 1 |
| cavebots | Delayed `7c0df85e496342f6b9d2829d7a920857`: 10.038s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0089, P03=0.0359, P04=0.0014, P05=0.0000, P06=0.1120, P07=0.0021, P08=2.0000, P08_processing_duration=0.0007, P09=10.0384, P10=7.2042, P11=7.2401, P12=171.3218, P12_agent_process=143.0983, P12_ppocr_worker_process=171.3218 | 1 |
| cavebots | Delayed `34671ed6ac344b85b6e5d394c287436e`: 10.035s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0037, P03=0.0341, P04=0.0003, P05=0.0000, P06=0.1236, P07=0.0004, P08=2.0000, P08_processing_duration=0.0005, P09=10.0353, P10=8.5426, P11=8.5768, P12=155.5121, P12_agent_process=106.3029, P12_ppocr_worker_process=155.5121 | 1 |
| cavebots | Delayed `20c5696f582d4b339a9e241674b30500`: 10.034s vs 10.000s | N/A | N/A | P01=0.0255, P02=0.0074, P03=0.0333, P04=0.0018, P05=0.0000, P06=0.5254, P07=0.0005, P08=3.0000, P08_processing_duration=0.0006, P09=10.0345, P10=7.5003, P11=7.5337, P12=171.3941, P12_agent_process=103.2793, P12_ppocr_worker_process=171.3941 | 1 |
| cavebots | Delayed `e0f16978b7314b64bb8d6117b5ca6c7a`: 10.034s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0038, P03=0.0336, P04=0.0002, P05=0.0000, P06=0.5110, P07=0.0002, P08=2.0000, P08_processing_duration=0.0004, P09=10.0344, P10=6.7548, P11=6.7884, P12=159.0856, P12_agent_process=103.9285, P12_ppocr_worker_process=159.0856 | 1 |
| cavebots | Delayed `d74bf12c80624b4eba0ac9a0651a5bd6`: 10.034s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0041, P03=0.0331, P04=0.0002, P05=0.0001, P06=0.1800, P07=0.0005, P08=2.0000, P08_processing_duration=0.0007, P09=10.0342, P10=8.9355, P11=8.9686, P12=183.2552, P12_agent_process=142.3491, P12_ppocr_worker_process=183.2552 | 1 |
| cavebots | Delayed `b3ca2ee019c342789936a34af6f676a2`: 10.033s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0045, P03=0.0318, P04=0.0003, P05=0.0000, P06=0.6266, P07=0.0002, P08=3.0000, P08_processing_duration=0.0005, P09=10.0329, P10=7.2721, P11=7.3039, P12=157.5334, P12_agent_process=168.2098, P12_ppocr_worker_process=157.5334 | 1 |
| cavebots | Delayed `9b500fdab93340a88fa731bce7225fea`: 10.033s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0035, P03=0.0315, P04=0.0002, P05=0.0000, P06=0.5011, P07=0.0006, P08=3.0000, P08_processing_duration=0.0003, P09=10.0327, P10=7.6151, P11=7.6466, P12=147.4598, P12_agent_process=167.8235, P12_ppocr_worker_process=147.4598 | 1 |
| cavebots | Delayed `4358156deee04cdcbecb67e27b12a34e`: 10.032s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0034, P03=0.0315, P04=0.0002, P05=0.0000, P06=0.6271, P07=0.0004, P08=3.0000, P08_processing_duration=0.0005, P09=10.0323, P10=7.8978, P11=7.9293, P12=162.1283, P12_agent_process=118.5041, P12_ppocr_worker_process=162.1283 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0002 | 0.0006 | 0.0010 | 39 |
| off_line | Strategic prompt construction (P02) | 0.0004 | 0.0021 | 0.0023 | 39 |
| off_line | Scheduled to inference submission (P03) | 0.0015 | 0.0028 | 0.0034 | 39 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0013 | 744 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 23 |
| off_line | Gameplay callback duration (P06) | 0.1425 | 0.2746 | 0.4102 | 744 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 1.6217 | 1.8878 | 39 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 5.0000 | 744 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0004 | 0.0008 | 0.0045 | 744 |
| off_line | Strategic request interval (P09) | 7.6158 | 11.6184 | 11.6984 | 38 |
| off_line | Strategic inference duration (P10) | 2.2074 | 5.8369 | 5.9626 | 38 |
| off_line | Total strategic request duration (P11) | 2.2082 | 5.8392 | 5.9660 | 38 |
| off_line | Agent/OCR worker CPU utilization (P12) | 125.6040 | 202.8483 | 252.0146 | 1466 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.0561 | 137.2831 | 184.5586 | 744 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 155.2301 | 219.1389 | 252.0146 | 722 |
| off_line | Delayed strategic requests | N/A | N/A | 13 | 13 |
| off_line | Delayed `f7109a3334a04089bb91583fbd78308e`: 11.698s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0020, P03=0.0025, P04=0.0001, P05=0.0000, P06=0.2259, P07=0.2077, P08=2.0000, P08_processing_duration=0.0004, P09=11.6984, P10=3.3290, P11=3.3314, P12=138.7102, P12_agent_process=100.3573, P12_ppocr_worker_process=138.7102 | 1 |
| off_line | Delayed `a228cf9c2ae443e09fe7880c294dcdc1`: 11.618s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0021, P03=0.0025, P04=0.0001, P06=0.1172, P07=0.0006, P08=2.0000, P08_processing_duration=0.0005, P09=11.6184, P12=128.3299, P12_agent_process=100.7806, P12_ppocr_worker_process=128.3299 | 1 |
| off_line | Delayed `1d3ba90f39ac4dc8bd46d9486e24524f`: 11.192s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0020, P03=0.0034, P04=0.0001, P06=0.1046, P07=0.0005, P08=1.0000, P08_processing_duration=0.0003, P09=11.1919, P10=5.9626, P11=5.9660, P12=133.3006, P12_agent_process=101.6771, P12_ppocr_worker_process=133.3006 | 1 |
| off_line | Delayed `eca7000524a94b8d85f9ffe870355773`: 10.138s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0017, P03=0.0023, P04=0.0001, P05=0.0000, P06=0.1659, P07=0.1387, P08=4.0000, P08_processing_duration=0.0003, P09=10.1382, P10=3.9808, P11=3.9831, P12=149.5293, P12_agent_process=119.5497, P12_ppocr_worker_process=149.5293 | 1 |
| off_line | Delayed `25949c3a87374fe18da753f296bdf436`: 10.138s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0018, P03=0.0023, P04=0.0001, P05=0.0000, P06=0.1668, P07=0.1384, P08=3.0000, P08_processing_duration=0.0003, P09=10.1377, P10=4.4238, P11=4.4261, P12=151.8661, P12_agent_process=100.5832, P12_ppocr_worker_process=151.8661 | 1 |
| off_line | Delayed `36c38e2ae4c24c29b1f3b5dcf4f6fbf7`: 10.031s vs 10.000s | N/A | N/A | P01=0.0006, P02=0.0002, P03=0.0009, P04=0.0000, P05=0.0000, P06=0.0711, P07=0.0000, P08=2.0000, P08_processing_duration=0.0001, P09=10.0314, P10=2.2198, P11=2.2207, P12=130.4039, P12_agent_process=110.3645, P12_ppocr_worker_process=130.4039 | 1 |
| off_line | Delayed `b0633a86d46d4ff097e026314d00332e`: 10.002s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0021, P03=0.0024, P04=0.0001, P06=0.2006, P07=0.0020, P08=4.0000, P08_processing_duration=0.0004, P09=10.0019, P10=2.2988, P11=2.3013, P12=169.8855, P12_agent_process=100.8405, P12_ppocr_worker_process=169.8855 | 1 |
| off_line | Delayed `ba4ee48377814609a17f3352da2598b5`: 10.001s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0018, P03=0.0022, P04=0.0001, P05=0.0000, P06=0.1613, P07=0.0014, P08=3.0000, P08_processing_duration=0.0004, P09=10.0013, P10=4.2360, P11=4.2382, P12=186.9054, P12_agent_process=101.6063, P12_ppocr_worker_process=186.9054 | 1 |
| off_line | Delayed `ec649ca6173e430992fa00e5524abc41`: 10.001s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0020, P03=0.0023, P04=0.0001, P06=0.1989, P07=0.0009, P08=1.0000, P08_processing_duration=0.0005, P09=10.0007, P10=5.8369, P11=5.8392, P12=161.1268, P12_agent_process=100.4702, P12_ppocr_worker_process=161.1268 | 1 |
| off_line | Delayed `1489bf7a719b41eab3a94e8557d8d2dc`: 10.000s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0020, P03=0.0023, P04=0.0001, P06=0.2006, P07=0.0007, P08=2.0000, P08_processing_duration=0.0004, P09=10.0004, P10=4.3811, P11=4.3834, P12=210.7173, P12_agent_process=100.5765, P12_ppocr_worker_process=210.7173 | 1 |
| off_line | Delayed `f21daf3ca7e54dbdb9dc8aedc27536e5`: 10.000s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0017, P03=0.0021, P04=0.0001, P06=0.1537, P07=0.0006, P08=4.0000, P08_processing_duration=0.0004, P09=10.0004, P10=4.0421, P11=4.0442, P12=153.7575, P12_agent_process=101.4184, P12_ppocr_worker_process=153.7575 | 1 |
| off_line | Delayed `72adcc9a87b041caa080d81017954513`: 10.000s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0023, P03=0.0028, P04=0.0002, P06=0.0854, P07=0.0003, P08=3.0000, P08_processing_duration=0.0006, P09=10.0002, P10=3.8195, P11=3.8223, P12=201.5864, P12_agent_process=102.1938, P12_ppocr_worker_process=201.5864 | 1 |
| off_line | Delayed `fd1148a85e9944b1b9e10235ae2715b0`: 10.000s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0019, P03=0.0022, P04=0.0001, P05=0.0000, P06=0.1517, P07=0.0007, P08=3.0000, P08_processing_duration=0.0005, P09=10.0001, P10=5.5026, P11=5.5047, P12=183.2102, P12_agent_process=101.2283, P12_ppocr_worker_process=183.2102 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 7475 | 0 | 7475 | 0 |
| blarglike | 6339 | 0 | 6339 | 0 |
| cavebots | 4653 | 0 | 4653 | 0 |
| off_line | 4669 | 0 | 4669 | 0 |
