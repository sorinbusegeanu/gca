# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score rose to $390 by 69.8s, then reset to $0 by 72.8s and recovered to only $40 by the end; final normalized score was 0.0677. The run showed an early scoring phase followed by a likely death/reset and a much weaker second phase. Gameplay-outcome instrumentation assessed 0/99 eligible executions, so action-level effectiveness is mostly unknown. Repeated stationary firing with S and left-click dominated later play; some individual actions had recorded positive score changes, but the long unchanged-score stretches suggest this pattern was often unproductive. Avoid attributing success or failure to screen movement alone.
Evidence: benchmark_score.scoring_records, gameplay_outcome_metrics, score_progression, executions, input_activity.repeated_action_candidates_requiring_visual_result_check[4], gga-1:asteroid_capitalist:244, gga-1:asteroid_capitalist:320, gga-1:asteroid_capitalist:1568, gga-1:asteroid_capitalist:1988

#### Recovery

Start and restart both succeeded: 2/2 confirmed, averaging 2.15s (start 1.99s; restart 2.31s). The score reset after 69.8s is consistent with losing a life/round, and restart was confirmed around 69.4–71.4s. The trace does not establish the exact cause of the reset; no failure messages were detected.
Evidence: start_restart_metrics, score_progression, current_state_metrics, gameplay_failure_metrics

#### Execution

Execution infrastructure was generally reliable: zero validation or execution failures and 100 completed verified steps in the summarized step counts. However, strategic scripts were often marked pending/unconfirmed, and requested multi-second holds were truncated to 200ms/400ms in examples. Repeated fixed-direction S+fire patterns continued for long periods; deterministic score deltas show isolated gains (e.g., +20, +40) and losses (large negative resets), but most sampled executions have no score delta. Causal effectiveness is therefore uncertain.
Evidence: script_execution, strategic_requests, executions, input_activity.repeated_action_candidates_requiring_visual_result_check[4]

#### Strategic LLM

Recommendations were broadly relevant (aim/fire at visible enemy clusters, move while firing), but weakly targeted and too slow for a moving shooter: responses took about 7.15s mean, recommendations took about 10.04s source-to-execution, and 10 requests exceeded the expected 10s interval. Only 2 strategic executions were correlated for freshness assessment; one recommendation was stale and one uncertain spatially. Many responses generated scripts without an evidence-backed recommended script, and those shown often remained unconfirmed. Contribution to score cannot be reliably attributed; strategy did not prevent the sharp score reset or long later plateau.
Evidence: strategic_llm, strategic_performance_metrics, delayed_requests, recommendation_freshness_metrics, strategic_requests, script_changes

#### OCR

OCR frequently captured score/lives cues, but the aggregate is noisy: 2,982 recognized text regions, zero classified failure messages, and all 2,982 awaiting strategic assessment. Useful score readings in supplied screenshots include $20, $40, $240, $320, $0, and $40; lives also visibly declined before the reset and were restored after it. No explicit game failure text was identified; the title-screen footer OCR is garbled and not an instruction.
Evidence: gameplay_failure_metrics, gga-1:asteroid_capitalist:244, gga-1:asteroid_capitalist:320, gga-1:asteroid_capitalist:800, gga-1:asteroid_capitalist:1112, gga-1:asteroid_capitalist:1568, gga-1:asteroid_capitalist:1988

#### Memory

Strategic memory retained controls, objective, enemy/obstacle descriptions, and a general aim-and-fire-while-moving heuristic. It did not reliably retain a calibrated, demonstrated winning policy: findings repeatedly conflicted with the trace (e.g., claiming $0/eight lives late in the run), and no execution outcome assessments were available. The title screen provides the significant instruction: use WASD/arrows to move and mouse to aim/shoot; game context specifies hold left mouse to fire continuously and score comes from kills.
Evidence: strategic_memory, current_findings, game_context, gameplay_outcome_metrics, gga-1:asteroid_capitalist:4

#### Prioritized recommendations

1. Make score and lives extraction robust and reconcile state across observations before acting; explicitly detect resets and rebuild the policy from the new state. The run lost most accumulated score around 69.8–72.8s. (evidence: score_progression, current_state_metrics, gameplay_failure_metrics, gga-1:asteroid_capitalist:1568)
2. Replace long fixed S+fire repetition with short, feedback-driven cycles: aim at a current enemy cluster, fire while maneuvering, then check score/lives and change aim or movement when score stalls. Validate against score deltas, not pixel changes alone. (evidence: input_activity.repeated_action_candidates_requiring_visual_result_check[4], score_progression, gameplay_outcome_metrics, gga-1:asteroid_capitalist:396, gga-1:asteroid_capitalist:800)
3. Reduce strategic decision latency and refresh spatial recommendations immediately before execution; avoid executing stale target coordinates and ensure scripts actually run for their requested duration or are intentionally short. (evidence: strategic_performance_metrics, recommendation_freshness_metrics, verified_steps, strategic_requests)
4. Add trace-linked outcome assessment for eligible executions, including score/lives before and after; this run had no assessed outcomes despite substantial input and score evidence, preventing confident identification of the best action pattern. (evidence: gameplay_outcome_metrics, executions, score_progression)

### blarglike

**Status:** complete

#### Gameplay

Score peaked at 2, then fell to 1; final state was Floor 1, Nutrients 1, Battery 0. The run spent many actions exploring/repeating directions without increasing nutrients or reaching a stable descent. Floor changes show descent was achieved at least once, but no subsequent floor progress was sustained. Outcome labeling is unavailable: 0/94 executions were assessed, so individual moves cannot reliably be called effective or ineffective. Battery pickups did sometimes replenish power; idle actions did not change battery or score. Paired-key inputs and long directional runs are suspect, but their specific movement outcomes are uncertain.
Evidence: gga-1:blarglike:1992, gga-1:blarglike:280, gga-1:blarglike:400, gga-1:blarglike:840, gga-1:blarglike:1144, gga-1:blarglike:1156, gga-1:blarglike:1700, gga-1:blarglike:1892, d2ca0aa1dfea406190d4b09686eaa1bb, 491dc027d71046819d30aa13971f91ca, e31e468b6b3f4ee6b49c3ae54058e58d, 6dd912b3438245f58d040e85e96c8fcc

#### Recovery

Start and restart were both confirmed. Start averaged 2.65 s; restart averaged 8.94 s, a notable delay. The single restart did not yield durable recovery: score later fell from 2 to 1 and the run ended with empty battery. No failure messages were captured, so restart-trigger text cannot be assessed. Final telemetry reports active lifecycle despite battery 0, while OCR shows a partial '==' marker; terminal-screen interpretation remains uncertain.
Evidence: 6995c9cb418b42acaf7bda0d1e46a05d, c1b45592ddde47519a4c241620f51f45, f72489c3f2874bf7b2a4d8d40fe85c96, gga-1:blarglike:1992

#### Execution

Physical execution was generally reliable: 103 verified steps completed with no validation failures, execution failures, or mismatches. However, physical success did not imply gameplay progress. Many repeated same-direction chunks occurred (including 10 right actions and 5 left actions), and some directional actions cost battery without score/resource gain. One late strategic action remained pending/unconfirmed. A single 200 ms action could coincide with large battery swings, so those changes should not be attributed to the keypress alone; battery pickup attribution is plausible but not proven from pixels.
Evidence: cpu-keys-63779fc5954c, cpu-keys-967211a9c368, move_down_2, 51be686ce5ca4376924a766a247c6ed6, 0aa3a305b1f84c9a8fecb6a11d8d8438, 491dc027d71046819a4c241620f51f45

#### Strategic LLM

17 requests produced 14 responses; 1 was unanswered, with mean response latency 6.8 s. Strategic guidance correctly stated the score formula and the need to collect nutrients/batteries and descend, but repeatedly offered generic cardinal moves rather than a short, validated route. Recommendations often relied on stale frames: source-to-execution median 12.46 s, p95 17.95 s; spatial evidence was unavailable for all 27 correlated executions. The repeated directional batches did not produce documented nutrient gains, and the run ultimately lost a floor. Contribution is therefore weak; exact move efficacy remains unassessed.
Evidence: 22dc794b7e434b5388c821018037b620, a57ce9c85ca349ba943cd0558865124b, 3129468f8da9411997d6c152e5f69f65, 67e730b826fa4fffa470cfcf9351698c, c3d7f3c40f7144349e82c6e7e1ca6824, d727d9dd73e74a098e8972a1bfac0815

#### OCR

OCR consistently tracked Battery and score/resource HUD values, including Battery 0 and Nutrients 1 near the end. It did not detect or classify any failure messages (0 detected; 0 state failure messages). Many of 2,297 recognized text regions were low-value fragments or unclassified, so terminal instructions and small on-screen notices may have been missed; no specific failure instruction can be confidently reported.
Evidence: gga-1:blarglike:644, gga-1:blarglike:1468, gga-1:blarglike:1916, gga-1:blarglike:1992

#### Memory

Strategic memory retained useful general facts: score = floor × nutrients, moves cost battery, and resources/stairs should be prioritized. But findings were repeatedly stale or internally inconsistent (for example, locations and battery values differed across responses), and submitted execution histories included pending/unverified entries. The actionable route was not retained as a verified plan, and no evidence shows memory improved outcomes.
Evidence: 8542fd93a84d4388be47dce555f38eac, 22dc794b7e434b5388c821018037b620, 3129468f8da9411997d6c152e5f69f65, 67e730b826fa4fffa470cfcf9351698c, d727d9dd73e74a098e8972a1bfac0815

#### Prioritized recommendations

1. Replace repeated blind directional batches with closed-loop movement: issue one grid step, wait for animation, re-read player position and HUD, then update the route. Stop or replan when a move fails to advance; avoid wall bumps and loops because each move costs battery. (evidence: gga-1:blarglike:280, gga-1:blarglike:400, gga-1:blarglike:960, gga-1:blarglike:1216, gga-1:blarglike:1992)
2. Use a verified resource-and-exit policy: target reachable batteries to sustain movement, collect nearby nutrients when the path cost is justified, then descend promptly. Do not spend the remaining battery pursuing speculative distant pickups; verify each pickup through HUD deltas before continuing. (evidence: gga-1:blarglike:840, gga-1:blarglike:1144, gga-1:blarglike:1700, gga-1:blarglike:1892, d2ca0aa1dfea406190d4b09686eaa1bb)
3. Make strategic recommendations time-sensitive and spatially grounded: refresh screenshots/state before selecting actions, produce a short ordered route with confidence/alternatives, and discard stale recommendations rather than replaying generic cardinal scripts. (evidence: 22dc794b7e434b5388c821018037b620, 3129468f8da9411997d6c152e5f69f65, 67e730b826fa4fffa470cfcf9351698c, c3d7f3c40f7144349e82c6e7e1ca6824)
4. Improve evidence collection and terminal handling: classify OCR messages, assess representative action outcomes using paired state/HUD evidence, and explicitly confirm battery-zero/restart state before issuing another run action. (evidence: gga-1:blarglike:1992, 51be686ce5ca4376924a766a247c6ed6, d727d9dd73e74a098e8972a1bfac0815)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized), below the 600 s win condition. The run dug a short tunnel and gathered some resources, but did not establish visible production or defenses; by the end the view still shows the Core/tunnel and repeated unreachable-block feedback. The trace has no assessed action outcomes, so individual effectiveness is uncertain. Large batches of repeated clicks and key presses, often without a verified state result, wasted opportunities to adapt.
Evidence: gga-1:cavebots:1996, gga-1:cavebots:1340, gga-1:cavebots:1732, gga-1:cavebots:1980

#### Recovery

No start or restart opportunities were measured: start_count and restart_count are both 0. The 99 s score progression is survival-time accumulation, not proof of an effective PLAY/restart sequence. Whether battle-start handling was missed or simply not represented in these metrics is uncertain.
Evidence: health-step-1, stop-final

#### Execution

Physical execution generally succeeded (88 completed verified steps; no execution failures), but this did not establish gameplay success. Repeated clicks at the same coordinates and repeated R/Q inputs show poor feedback-driven adjustment. Failures include a strategic response rejected as invalid because recovery_action used an unsupported key; one action was pending/unconfirmed at trace end. Resource observations show some gains (Iron 0→4, Stone 0→2), but many clicks had no resource delta and should not be called effective solely from pixel changes.
Evidence: 85b17a5127854f3cb74e1943d70aab55, 00138b49cb1b44cbbba74df7edfde5c9, cecc8bc73dac4866bbcb3a4cd20cd2a0, c41da7e30b924c849f632e5d9c67722b, e27c5117b06d4478884e2e1b92d502d5

#### Strategic LLM

12 requests yielded 11 responses: 10 valid findings and 1 invalid response; one request was unanswered. Recommendations repeatedly targeted digging around the Core and extending right/down, but were often spatially stale by execution (3 stale, 5 uncertain) after roughly 9.6 s source-to-execution median. Findings correctly noted unreachable blocks and the indestructible boundary, but did not reliably translate these observations into verified construction of generators, turrets, or factories. Contribution to score is unproven because outcomes were unassessed.
Evidence: 85b17a5127854f3cb74e1943d70aab55, 29745f07eace4f879ceee580a51b53e8, 8493f904c7ba40d69deee580a51b53e8, 7121e379460d4a0ea9c587850de9bcd0, 2c0c06f6951547169b712e5bdd7ec2f4

#### OCR

OCR repeatedly captured actionable feedback: “Unreachable block,” “Error: can’t dig here,” and “Outer block (indestructible),” plus contextual hints that blocks are diggable or the Core can move. Failure-message metrics classify none of 1,465 OCR regions, so recognition was not being converted into reliable strategic failure handling. OCR contains substantial repeated/noisy text; treat isolated fragments cautiously.
Evidence: gga-1:cavebots:820, gga-1:cavebots:1388, gga-1:cavebots:1996, gga-1:cavebots:1340

#### Memory

Strategic memory retained useful context about the Core, tunnel, resources, unreachable targets, and the need to dig adjacent blocks. However, it repeatedly carried forward incorrect/uncertain Core locations and plans to repeat nearby digs despite recurring failure text. No persistent cross-episode memory is evidenced (one episode only); usefulness beyond this run is unknown.
Evidence: 582ca3b44fea489eb049a293c3de77fa, 8493f904c7ba40d69ceee580a51b53e8, 29745f07eace4f879ceee580a51b53e8, 2c0c06f6951547169b712e5bdd7ec2f4

#### Prioritized recommendations

1. Gate each dig/build/move action on fresh visual state and contextual hints; after “can't dig” or “unreachable,” stop retrying that coordinate and select a clearly adjacent diggable tile. Verify the result before proceeding. (evidence: gga-1:cavebots:820, gga-1:cavebots:1388, gga-1:cavebots:1732, gga-1:cavebots:1996)
2. Replace long repeated CPU click/key batches with short, state-checked actions. Avoid repeated R/Q without confirming an eligible hovered building spot; the trace shows no verified building outcome. (evidence: execution:step_status_counts, gga-1:cavebots:1580, gga-1:cavebots:1996)
3. Make strategic recommendations faster and spatially grounded in the latest screenshot; discard stale coordinates and revise plans when the map/camera changes. Median recommendation source-to-execution delay was about 9.6 s. (evidence: recommendation_freshness_metrics, 8493f904c7ba40d69ceee580a51b53e8, 29745f07eace4f879ceee580a51b53e8)
4. Validate the recovery_action schema before sending strategic output, and explicitly harvest or handle unanswered responses so invalid/unanswered requests do not interrupt planning. (evidence: 85b17a5127854f3cb74e1943d70aab55, b61ef41a1b924cfaba93e37393291e06)
5. Prioritize the game objective after initial digging: use confirmed resources to build generators, turrets, and bot factories, then defend or pursue the mutant base. The trace does not show these structures or a win; which build order is optimal remains uncertain. (evidence: gga-1:cavebots:1340, gga-1:cavebots:1996)

### off_line

**Status:** complete

#### Gameplay

Very low result: peak/high score was 44 (normalized 0.0563); the terminal score was 2. Across 100 seconds, score repeatedly rose during active runs then reset after death, indicating short survivals rather than sustained time on the green line. Objective-state measurements and assessed execution outcomes are absent, so exact action effects and causes cannot be established. [health-step-196, health-step-206, health-step-301, health-step-311, health-step-391, stop-final]
Evidence: health-step-196, health-step-206, health-step-301, health-step-311, health-step-391, stop-final, gga-1:off_line:212, gga-1:off_line:884, gga-1:off_line:1340

#### Recovery

Initial start confirmed in 0.81 s. There were 13 restart opportunities; 12 confirmed, with mean confirmed restart latency 3.26 s and one long 14.82 s delay. A final restart was still pending/unverified at termination, so end-of-run recovery was not confirmed. [939969a0cd904b7393af32c69bb0ad2f, a4deb826d6b648cea962c781310fe4f7, 7fc872127eb547faa891dcdc564222c3, 358c31eac60f4e7da1fa0e561fb0c755]
Evidence: 939969a0cd904b7393af32c69bb0ad2f, a4deb826d6b648cea962c781310fe4f7, 7fc872127eb547faa891dcdc564222c3, 358c31eac60f4e7da1fa0e561fb0c755

#### Execution

Input delivery was reliable overall: 189 verified steps completed, with no validation or execution failures. Repeated steering sequences included ArrowRight, ArrowDown+ArrowLeft, and ArrowRight+ArrowUp, but outcome assessment is 0/125 and score/health changes are unavailable; do not label these individually effective or ineffective. The 34.8–37.8 s idle interval overlaps a later score rise, but causality is unproven. [004d30218f8444cfaaa8352e50240ac5, 8ff69e197a724886b70a147e5602166f, e6f48d3273a24b3494848605eb163cd8, 08072018d78143adb9d55a5753bd4e2b, f497bbc9fad948e4ad945232ae43b8ef]
Evidence: 004d30218f8444cfaaa8352e50240ac5, 8ff69e197a724886b70a147e5602166f, e6f48d3273a24b3494848605eb163cd8, 08072018d78143adb9d55a5753bd4e2b, f497bbc9fad948e4ad945232ae43b8ef

#### Strategic LLM

17 requests yielded 7 responses; 16 terminal and 1 unanswered, with no classified findings or correlated executions. Strategic recommendation quality and contribution therefore cannot be assessed; evidence indicates sparse response harvest relative to requests, not proven gameplay harm. [65f3e3d3e20b4445b7f121c628cf78ff]
Evidence: 65f3e3d3e20b4445b7f121c628cf78ff

#### OCR

OCR repeatedly captured actionable rules: remain on the green line, collect blue healing squares, avoid orange squares, and use arrow keys; the score is time on the line. No failure messages were detected/classified. Repeated OCR noise and repeated rule text are not evidence of game failure. [gga-1:off_line:4, gga-1:off_line:1992]
Evidence: gga-1:off_line:4, gga-1:off_line:1992

#### Memory

No strategic memory records were supplied, so useful or retained memory cannot be confirmed. [strategic_requests, strategic_memory]
Evidence: strategic_requests, strategic_memory

#### Prioritized recommendations

1. Replace repeated fixed 200 ms direction chunks with feedback-driven steering: detect player position relative to the green line, make short corrections, and re-check before continuing. The score repeatedly plateaued or reset despite repeated direction patterns; validate changes with per-action score/health outcomes before attributing gains. (evidence: health-step-196, health-step-206, health-step-301, health-step-311, health-step-391, gameplay_outcome_metrics)
2. Improve recovery efficiency: confirm death/restart state, issue Space promptly, and verify the next active state; investigate the 14.82 s restart and avoid ending with an unverified restart. (evidence: a4deb826d6b648cea962c781310fe4f7, 7fc872127eb547faa891dcdc564222c3, 358c31eac60f4e7da1fa0e561fb0c755)
3. Correlate strategy responses with current screenshots and executions, and harvest/track completed requests so recommendations can be evaluated for freshness and score contribution. (evidence: 65f3e3d3e20b4445b7f121c628cf78ff, recommendation_freshness_metrics, strategic_performance_metrics)
4. Record structured score/health deltas and before/after action assessments; current coverage leaves all eligible gameplay outcomes unassessed, preventing reliable identification of effective versus ineffective patterns. (evidence: gameplay_outcome_metrics, objective_indicator_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Gameplay outcome assessment is effectively absent across all four games (0 assessed executions reported), so action-level learning and reliable causal attribution are unavailable; pixel changes must not substitute for score/resource outcomes [gameplay_outcome_metrics, executions].
- OCR text is captured but not strategically classified: thousands of recognized regions per game await assessment, while failure-message counts remain zero—including CaveBots’ repeated “Unreachable block” / “can't dig here” feedback [gameplay_failure_metrics, gga-1:cavebots:820, gga-1:cavebots:1996].
- Strategic requests are slow or incompletely harvested. Multi-second responses and roughly 9–12s source-to-action delays leave spatial recommendations stale or uncertain in Asteroid Capitalist, Blarglike, and CaveBots; Off Line had only 7 responses from 17 requests and no correlated executions [strategic_request_counts, recommendation_freshness, strategic_performance_metrics].
- Physical input delivery is mostly sound, but pending/unconfirmed actions occur at run ends and at least one requested long hold was truncated to a short physical hold; report execution confirmation and duration faithfully [script_execution_counts, verified_steps].

### Game-specific problems

- Asteroid Capitalist: normalized score was 0.0677; score rose to 390, then reset to 0 and only recovered to 40. The run needs reset-aware adaptation and more targeted play rather than prolonged fixed S+fire repetition [benchmark_score.scoring_records, score_progression, executions].
- Blarglike: normalized score was 0.0011; final state was floor 1, nutrients 1, battery 0. Repeated directional exploration did not sustain descent or resource progress; battery-aware route planning is the dominant game-specific need [benchmark_score.scoring_records, gga-1:blarglike:1992].
- CaveBots: normalized score was 0.165 (99s versus the stated 600s win condition). Digging/resources did not transition into visible production or defenses, and recurring unreachable/can't-dig feedback did not stop repeated attempts [benchmark_score.scoring_records, gga-1:cavebots:1340, gga-1:cavebots:1996].
- Off Line: normalized score was 0.0563; peak/high score 44 but terminal score 2, with repeated short runs/resets. No objective-state or action-outcome telemetry supports a calibrated survival policy [benchmark_score.scoring_records, score_progression, gga-1:off_line:4].

### Transferable gameplay knowledge

- Prefer short closed-loop actions with a fresh state/HUD check; only promote an action pattern when score, health, or resource deltas confirm progress [gameplay_outcome_metrics, score_progression].
- Treat explicit game text as policy constraints: Off Line says stay on the green line, avoid orange hazards, collect blue healing squares, and score is time on the line; CaveBots’ unreachable/can't-dig feedback should invalidate that target [gga-1:off_line:4, gga-1:off_line:1992, gga-1:cavebots:820, gga-1:cavebots:1996].
- For resource-limited navigation, route around confirmed pickups and exits while checking each HUD delta; Blarglike confirms movement costs battery and score depends on floor × nutrients [gga-1:blarglike:644, gga-1:blarglike:1916].
- For CaveBots, treat initial digging/resources as setup only: the observed objective gap is failure to establish production/defenses, so build progression must be explicitly verified before extending the tunnel [gga-1:cavebots:1340, gga-1:cavebots:1996].

### Script consolidation decisions

- Replace near-duplicate registered scripts with parameterized primitives: directional move, aim/fire, dig, click/build, start/restart. Preserve only meaningful variants (direction, target, duration) instead of proliferating one-off coordinate/duration IDs [script_changes].
- Keep game-specific controllers separate: Asteroid Capitalist needs target-aware aim/maneuver/fire; Blarglike needs battery-budgeted grid navigation; CaveBots needs adjacent-tile digging then verified building; Off Line needs line-relative steering and hazard avoidance [script_changes, game_context, gga-1:off_line:4].
- Standardize short action chunks and a shared observe→act→verify→replan wrapper; do not consolidate distinct game mechanics into a single fixed sequence [verified_steps, score_progression].

### Prioritized recommendations

- P1 — Add reliable per-action outcome measurement and OCR-to-state classification (score/health/resources, failure cues, reset/lifecycle), then use those signals to stop ineffective repeats. This enables evidence-based optimization across all games [gameplay_outcome_metrics, gameplay_failure_metrics].
- P2 — Replace long/repeated blind actions with short feedback loops and fresh state checks. This has the broadest likely score impact; apply game-specific targets from the transferable rules above [score_progression, executions, gga-1:cavebots:1996].
- P3 — Improve strategic scheduling: execute only fresh spatial advice, shorten decision-to-action latency, and harvest/close outstanding requests. Favor deterministic local policies for time-critical steering [recommendation_freshness, strategic_request_counts].
- P4 — Optimize each game’s bottleneck: reset detection and target switching in Asteroid Capitalist; battery-efficient nutrient/exit routing in Blarglike; stop invalid digs and verify build progression in CaveBots; green-line tracking and hazard avoidance in Off Line [score_progression, gga-1:blarglike:1992, gga-1:cavebots:820, gga-1:off_line:4].
- P5 — Consolidate scripts into reusable primitives and enforce execution confirmation/duration contracts; avoid treating successful input delivery as proof of gameplay effectiveness [script_changes, verified_steps].

## Deterministic evidence and metrics

## asteroid_capitalist — v3324-20261223_050138-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2982; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2982.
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

- Average findings length: 91.5 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3324-20261223_050138-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 82 change(s) across Battery: 6 increased and 76 decreased; maximum values changed in 0 reading(s); 82 change(s) overlap verified script executions. Progress attribution: 1 passive, 78 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2297; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2297.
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

- Average findings length: 93.4 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3324-20261223_050138-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 13 change(s) across Energy, Iron: 11 increased and 2 decreased; maximum values changed in 0 reading(s); 12 change(s) overlap verified script executions. Progress attribution: 1 passive, 8 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1465; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1465.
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

- Average findings length: 100.0 words across 10 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3324-20261223_050138-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1654; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1654.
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
| asteroid_capitalist | 1.99s | 2.31s | 2.15s | 2 | 0 |
| blarglike | 2.65s | 8.94s | 5.79s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.81s | 3.26s | 3.09s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 227 | 177 | 0 | 0 | 0 |
| blarglike | 211 | 143 | 325 | 0 | 0 |
| cavebots | 184 | 0 | 358 | 0 | 0 |
| off_line | 380 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/99 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/94 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/87 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/125 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 98/107 (91.6%) | 99/107 (92.5%) | 82/107 (76.6%) | 0/107 (0.0%) | 0/107 (0.0%) | 46/107 (43.0%) |
| blarglike | 102/103 (99.0%) | 94/103 (91.3%) | 70/103 (68.0%) | 0/103 (0.0%) | 91/103 (88.3%) | 33/103 (32.0%) |
| cavebots | 88/90 (97.8%) | 87/90 (96.7%) | 0/90 (0.0%) | 78/90 (86.7%) | 69/90 (76.7%) | 42/90 (46.7%) |
| off_line | 187/190 (98.4%) | 125/190 (65.8%) | 0/190 (0.0%) | 0/190 (0.0%) | 0/190 (0.0%) | 183/190 (96.3%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 99 | 0 | 0 | 0 | 0 | 0 | 0/99 |
| blarglike | 94 | 0 | 0 | 0 | 0 | 0 | 0/94 |
| cavebots | 87 | 0 | 0 | 0 | 0 | 0 | 0/87 |
| off_line | 125 | 0 | 0 | 0 | 0 | 0 | 0/125 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 2 | 7.54s / 8.46s | 2.51s / 3.16s | 10.04s / 10.31s | N/A |
| blarglike | 27 | 8.18s / 8.68s | 4.25s / 9.36s | 12.46s / 17.95s | N/A |
| cavebots | 8 | 8.63s / 9.16s | 0.83s / 1.99s | 9.56s / 10.58s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 1 | 1 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 3 | 5 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0289 | 0.0331 | 0.0331 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0038 | 0.0073 | 0.0073 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0356 | 0.2854 | 0.2854 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0038 | 227 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 9 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2142 | 0.4203 | 0.6839 | 227 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0012 | 0.1670 | 0.1670 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 5.0000 | 227 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0015 | 0.0054 | 227 |
| asteroid_capitalist | Strategic request interval (P09) | 10.1661 | 15.8510 | 15.8510 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 8.0667 | 8.7337 | 8.7337 | 10 |
| asteroid_capitalist | Total strategic request duration (P11) | 8.2410 | 8.7671 | 8.7671 | 10 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 126.7195 | 178.7059 | 347.7757 | 433 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.8051 | 197.9563 | 347.7757 | 227 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 144.2298 | 175.8125 | 230.4198 | 206 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `eced068ac6204d7facd7f1418b402df1`: 15.851s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0023, P03=0.0334, P04=0.0002, P05=0.0000, P06=0.4058, P07=0.0006, P08=4.0000, P08_processing_duration=0.0012, P09=15.8510, P10=8.7337, P11=8.7671, P12=152.3451, P12_agent_process=132.1302, P12_ppocr_worker_process=152.3451 | 1 |
| asteroid_capitalist | Delayed `8acd182923e44946a9af95fb5ad0ee3a`: 10.288s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0037, P03=0.2854, P04=0.0002, P05=0.0000, P06=0.2526, P07=0.0024, P08=3.0000, P08_processing_duration=0.0003, P09=10.2883, P10=7.8127, P11=8.0980, P12=230.4198, P12_agent_process=145.2742, P12_ppocr_worker_process=230.4198 | 1 |
| asteroid_capitalist | Delayed `4779d095dabf40b7b93ac64280ace379`: 10.252s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0046, P03=0.2505, P04=0.0003, P06=0.2353, P07=0.0012, P08=3.0000, P08_processing_duration=0.0009, P09=10.2522, P10=8.1335, P11=8.3840, P12=178.7059, P12_agent_process=101.2119, P12_ppocr_worker_process=178.7059 | 1 |
| asteroid_capitalist | Delayed `0ced67cf064f427bba96a5aaed4697c7`: 10.205s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0071, P03=0.0373, P04=0.0003, P05=0.0000, P06=0.2112, P07=0.1670, P08=3.0000, P08_processing_duration=0.0013, P09=10.2052, P10=8.6936, P11=8.7309, P12=142.1844, P12_agent_process=101.6742, P12_ppocr_worker_process=142.1844 | 1 |
| asteroid_capitalist | Delayed `bbab7f0e30974feb9925689b71b3b064`: 10.173s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0039, P03=0.0303, P04=0.0003, P06=0.2189, P07=0.1422, P08=3.0000, P08_processing_duration=0.0006, P09=10.1731, P12=143.0703, P12_agent_process=100.6435, P12_ppocr_worker_process=143.0703 | 1 |
| asteroid_capitalist | Delayed `57248ea27aa4468686d9943349ed91f4`: 10.159s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0073, P03=0.0374, P04=0.0003, P05=0.0000, P06=0.2095, P07=0.1214, P08=3.0000, P08_processing_duration=0.0005, P09=10.1592, P10=7.9998, P11=8.0372, P12=143.9855, P12_agent_process=100.8188, P12_ppocr_worker_process=143.9855 | 1 |
| asteroid_capitalist | Delayed `6e3fba110e604ab3a7ba0d58d255ff15`: 10.038s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0052, P03=0.0361, P04=0.0021, P05=0.0000, P06=0.1124, P07=0.0010, P08=3.0000, P08_processing_duration=0.0005, P09=10.0381, P10=6.0908, P11=6.1269, P12=163.7853, P12_agent_process=102.0906, P12_ppocr_worker_process=163.7853 | 1 |
| asteroid_capitalist | Delayed `57e13c12969e41ada3daa83b4a0dd6f1`: 10.037s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0038, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.2007, P07=0.0012, P08=2.0000, P08_processing_duration=0.0011, P09=10.0372, P10=8.4290, P11=8.4638, P12=131.0748, P12_agent_process=101.4743, P12_ppocr_worker_process=131.0748 | 1 |
| asteroid_capitalist | Delayed `302454d8ef81403db36f65643eee58c6`: 10.035s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0020, P03=0.0337, P04=0.0003, P05=0.0001, P06=0.0814, P07=0.0402, P08=1.0000, P08_processing_duration=0.0005, P09=10.0352, P10=8.4986, P11=8.5324, P12=148.4476, P12_agent_process=101.3398, P12_ppocr_worker_process=148.4476 | 1 |
| asteroid_capitalist | Delayed `f2f1e90514434081821af8cb9e016780`: 10.030s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0025, P03=0.0286, P04=0.0002, P05=0.0000, P06=0.2546, P07=0.0007, P08=3.0000, P08_processing_duration=0.0003, P09=10.0297, P10=7.5065, P11=7.5351, P12=134.2338, P12_agent_process=101.2947, P12_ppocr_worker_process=134.2338 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0330 | 0.0363 | 0.0363 | 17 |
| blarglike | Strategic prompt construction (P02) | 0.0031 | 0.0054 | 0.0054 | 17 |
| blarglike | Scheduled to inference submission (P03) | 0.0358 | 0.0397 | 0.0397 | 17 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0029 | 211 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.2790 | 0.8037 | 0.8622 | 211 |
| blarglike | Event loop scheduling delay (P07) | 0.0043 | 0.4260 | 0.4260 | 17 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 3.0000 | 4.0000 | 211 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0024 | 0.0070 | 211 |
| blarglike | Strategic request interval (P09) | 10.0425 | 10.4614 | 10.4614 | 16 |
| blarglike | Strategic inference duration (P10) | 7.1255 | 8.1690 | 8.1690 | 16 |
| blarglike | Total strategic request duration (P11) | 7.1646 | 8.2040 | 8.2040 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 137.3734 | 187.3589 | 225.3926 | 410 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.6215 | 161.7769 | 215.7569 | 211 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.5714 | 189.6285 | 225.3926 | 199 |
| blarglike | Delayed strategic requests | N/A | N/A | 14 | 14 |
| blarglike | Delayed `d727d9dd73e74a098e8972a1bfac0815`: 10.461s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0031, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.4731, P07=0.4260, P08=3.0000, P08_processing_duration=0.0018, P09=10.4614, P10=8.1690, P11=8.2040, P12=173.4393, P12_agent_process=100.4531, P12_ppocr_worker_process=173.4393 | 1 |
| blarglike | Delayed `fede832910f94a03a9c848a27474fc06`: 10.395s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0034, P03=0.0355, P04=0.0003, P06=0.4781, P07=0.3586, P08=2.0000, P08_processing_duration=0.0011, P09=10.3947, P10=5.5061, P11=5.5416, P12=157.1394, P12_agent_process=100.3197, P12_ppocr_worker_process=157.1394 | 1 |
| blarglike | Delayed `9158cc8982d74f62a13cea4b78b84669`: 10.157s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0054, P03=0.0385, P04=0.0004, P05=0.0000, P06=0.1243, P07=0.1184, P08=2.0000, P08_processing_duration=0.0001, P09=10.1573, P10=7.1380, P11=7.1765, P12=183.7878, P12_agent_process=100.8357, P12_ppocr_worker_process=183.7878 | 1 |
| blarglike | Delayed `c3d7f3c40f7144349e82c6e7e1ca6824`: 10.143s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0026, P03=0.0332, P04=0.0003, P05=0.0000, P06=0.2092, P07=0.1090, P08=3.0000, P08_processing_duration=0.0003, P09=10.1427, P10=7.5934, P11=7.6266, P12=144.8287, P12_agent_process=119.6112, P12_ppocr_worker_process=144.8287 | 1 |
| blarglike | Delayed `598e752d677f4684bcfa40c9594968b3`: 10.088s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0028, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.4890, P07=0.0527, P08=3.0000, P08_processing_duration=0.0005, P09=10.0878, P10=6.7362, P11=6.7709, P12=143.5179, P12_agent_process=100.3305, P12_ppocr_worker_process=143.5179 | 1 |
| blarglike | Delayed `0b3a41dba117474980dede9b66c035b7`: 10.071s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0035, P03=0.0356, P04=0.0002, P05=0.0000, P06=0.4893, P07=0.0351, P08=3.0000, P08_processing_duration=0.0013, P09=10.0714, P10=7.1440, P11=7.1795, P12=179.9409, P12_agent_process=99.8567, P12_ppocr_worker_process=179.9409 | 1 |
| blarglike | Delayed `67e730b826fa4fffa470cfcf9351698c`: 10.064s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0039, P03=0.0358, P04=0.0007, P05=0.0000, P06=0.1367, P07=0.0279, P08=3.0000, P08_processing_duration=0.0002, P09=10.0640, P10=7.2149, P11=7.2506, P12=225.3926, P12_agent_process=102.6410, P12_ppocr_worker_process=225.3926 | 1 |
| blarglike | Delayed `4ead6789af8a4c91aacb50cdc38235db`: 10.043s vs 10.000s | N/A | N/A | P01=0.0330, P02=0.0042, P03=0.0379, P04=0.0009, P06=0.1308, P07=0.0043, P08=3.0000, P08_processing_duration=0.0014, P09=10.0426, P12=199.7651, P12_agent_process=127.4829, P12_ppocr_worker_process=199.7651 | 1 |
| blarglike | Delayed `ea0e74c660404b438c4c0ccc58c16e04`: 10.042s vs 10.000s | N/A | N/A | P01=0.0363, P02=0.0031, P03=0.0397, P04=0.0003, P05=0.0000, P06=0.1182, P07=0.0020, P08=3.0000, P08_processing_duration=0.0002, P09=10.0424, P10=7.1129, P11=7.1526, P12=180.1066, P12_agent_process=122.2873, P12_ppocr_worker_process=180.1066 | 1 |
| blarglike | Delayed `a57ce9c85ca349ba943cd0558865124b`: 10.041s vs 10.000s | N/A | N/A | P01=0.0356, P02=0.0032, P03=0.0392, P04=0.0002, P05=0.0000, P06=0.3568, P07=0.0008, P08=3.0000, P08_processing_duration=0.0015, P09=10.0414, P10=6.2155, P11=6.2547, P12=164.0555, P12_agent_process=101.2610, P12_ppocr_worker_process=164.0555 | 1 |
| blarglike | Delayed `22dc794b7e434b5388c821018037b620`: 10.040s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0038, P03=0.0390, P04=0.0005, P05=0.0000, P06=0.1655, P07=0.0009, P08=3.0000, P08_processing_duration=0.0011, P09=10.0404, P10=6.6851, P11=6.7241, P12=172.0451, P12_agent_process=100.6137, P12_ppocr_worker_process=172.0451 | 1 |
| blarglike | Delayed `7537c8a21bd34d07b32a68937e0e3340`: 10.039s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0038, P03=0.0380, P04=0.0005, P05=0.0000, P06=0.4760, P07=0.0004, P08=3.0000, P08_processing_duration=0.0011, P09=10.0390, P10=8.0239, P11=8.0619, P12=178.0681, P12_agent_process=100.9472, P12_ppocr_worker_process=178.0681 | 1 |
| blarglike | Delayed `3129468f8da9411997d6c152e5f69f65`: 10.038s vs 10.000s | N/A | N/A | P01=0.0341, P02=0.0022, P03=0.0366, P04=0.0002, P05=0.0000, P06=0.3785, P07=0.0011, P08=3.0000, P08_processing_duration=0.0004, P09=10.0379, P10=7.1594, P11=7.1960, P12=167.1525, P12_agent_process=113.5271, P12_ppocr_worker_process=167.1525 | 1 |
| blarglike | Delayed `8542fd93a84d4388be47dce555f38eac`: 10.002s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0027, P03=0.0369, P04=0.0002, P05=0.0000, P06=0.0442, P07=0.0013, P08=1.0000, P08_processing_duration=0.0013, P09=10.0018, P10=6.5637, P11=6.6006, P12=196.5833, P12_agent_process=103.8411, P12_ppocr_worker_process=196.5833 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0312 | 0.0349 | 0.0349 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0048 | 0.0074 | 0.0074 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0369 | 0.5453 | 0.5453 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0016 | 0.0031 | 184 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1943 | 0.7818 | 0.8804 | 184 |
| cavebots | Event loop scheduling delay (P07) | 0.0970 | 0.4743 | 0.4743 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 184 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0019 | 0.0056 | 184 |
| cavebots | Strategic request interval (P09) | 10.2942 | 10.5483 | 10.5483 | 11 |
| cavebots | Strategic inference duration (P10) | 7.7540 | 9.2137 | 9.2137 | 11 |
| cavebots | Total strategic request duration (P11) | 7.8269 | 9.2477 | 9.2477 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 146.3221 | 188.5918 | 204.3967 | 346 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.5950 | 191.5723 | 200.8925 | 184 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 157.5645 | 188.3338 | 204.3967 | 162 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `50a1161882694ae680196d5873fb579c`: 10.548s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0053, P03=0.5453, P04=0.0003, P05=0.0000, P06=0.4740, P07=0.0021, P08=1.0000, P08_processing_duration=0.0007, P09=10.5483, P10=7.4224, P11=7.9677, P12=162.3765, P12_agent_process=179.2419, P12_ppocr_worker_process=162.3765 | 1 |
| cavebots | Delayed `85b17a5127854f3cb74e1943d70aab55`: 10.509s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0024, P03=0.0338, P04=0.0002, P05=0.0000, P06=0.4998, P07=0.4743, P08=1.0000, P08_processing_duration=0.0004, P09=10.5087, P10=6.6715, P11=6.7053, P12=146.3792, P12_agent_process=120.2950, P12_ppocr_worker_process=146.3792 | 1 |
| cavebots | Delayed `436b265ef1f5456cae3d2ed0c0af080b`: 10.467s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0058, P03=0.0372, P04=0.0014, P05=0.0000, P06=0.4718, P07=0.4296, P08=1.0000, P08_processing_duration=0.0006, P09=10.4673, P10=7.9790, P11=8.0162, P12=150.6225, P12_agent_process=191.5723, P12_ppocr_worker_process=150.6225 | 1 |
| cavebots | Delayed `8493f904c7ba40d69de083132127bd71`: 10.357s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0033, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.4674, P07=0.3206, P08=3.0000, P08_processing_duration=0.0004, P09=10.3569, P10=7.5389, P11=7.5740, P12=140.6461, P12_agent_process=170.0076, P12_ppocr_worker_process=140.6461 | 1 |
| cavebots | Delayed `b61ef41a1b924cfaba93e37393291e06`: 10.325s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0058, P03=0.0413, P04=0.0003, P06=0.5301, P07=0.2831, P08=2.0000, P08_processing_duration=0.0008, P09=10.3248, P12=195.4251, P12_agent_process=117.6062, P12_ppocr_worker_process=195.4251 | 1 |
| cavebots | Delayed `29745f07eace4f879ceee580a51b53e8`: 10.294s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0044, P03=0.0374, P04=0.0010, P05=0.0000, P06=0.4989, P07=0.2562, P08=1.0000, P08_processing_duration=0.0004, P09=10.2942, P10=7.4238, P11=7.4613, P12=188.5918, P12_agent_process=116.6555, P12_ppocr_worker_process=188.5918 | 1 |
| cavebots | Delayed `2c0c06f6951547169b712e5bdd7ec2f4`: 10.133s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0052, P03=0.0338, P04=0.0014, P05=0.0000, P06=0.4971, P07=0.0990, P08=1.0000, P08_processing_duration=0.0004, P09=10.1334, P10=7.7931, P11=7.8269, P12=176.3460, P12_agent_process=102.6348, P12_ppocr_worker_process=176.3460 | 1 |
| cavebots | Delayed `1b276c7a1b4d4cbc93f30cd629011312`: 10.111s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0054, P03=0.0339, P04=0.0003, P05=0.0000, P06=0.4698, P07=0.0761, P08=3.0000, P08_processing_duration=0.0023, P09=10.1106, P10=9.2137, P11=9.2477, P12=154.7867, P12_agent_process=103.5940, P12_ppocr_worker_process=154.7867 | 1 |
| cavebots | Delayed `7121e379460d4a0ea9c587850de9bcd0`: 10.040s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0074, P03=0.0383, P04=0.0003, P05=0.0000, P06=0.2055, P07=0.0008, P08=2.0000, P08_processing_duration=0.0004, P09=10.0398, P10=7.6116, P11=7.6500, P12=148.3187, P12_agent_process=100.7965, P12_ppocr_worker_process=148.3187 | 1 |
| cavebots | Delayed `b712987d3e5e44a09772d18571ade299`: 10.038s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0044, P03=0.0367, P04=0.0003, P05=0.0000, P06=0.2749, P07=0.0007, P08=3.0000, P08_processing_duration=0.0003, P09=10.0378, P10=7.7540, P11=7.7907, P12=169.6247, P12_agent_process=187.7385, P12_ppocr_worker_process=169.6247 | 1 |
| cavebots | Delayed `658c282bc1d54dd79b6c58e09ee5866b`: 10.033s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0031, P03=0.0321, P04=0.0009, P05=0.0000, P06=0.1045, P07=0.0008, P08=2.0000, P08_processing_duration=0.0006, P09=10.0335, P10=9.1407, P11=9.1728, P12=167.3404, P12_agent_process=101.3867, P12_ppocr_worker_process=167.3404 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0004 | 0.0010 | 0.0010 | 17 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0020 | 0.0020 | 17 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0023 | 0.0023 | 17 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0006 | 380 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 7 |
| off_line | Gameplay callback duration (P06) | 0.0901 | 0.1935 | 0.2688 | 380 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 4.8234 | 4.8234 | 17 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 380 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0006 | 0.0030 | 380 |
| off_line | Strategic request interval (P09) | 5.2869 | 10.0016 | 10.0016 | 16 |
| off_line | Strategic inference duration (P10) | 2.0578 | 4.1826 | 4.1826 | 16 |
| off_line | Total strategic request duration (P11) | 2.0588 | 4.1849 | 4.1849 | 16 |
| off_line | Agent/OCR worker CPU utilization (P12) | 128.0489 | 220.7827 | 260.9438 | 742 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.2109 | 134.0067 | 152.0302 | 380 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 174.6419 | 232.5655 | 260.9438 | 362 |
| off_line | Delayed strategic requests | N/A | N/A | 1 | 1 |
| off_line | Delayed `65f3e3d3e20b4445b7f121c628cf78ff`: 10.002s vs 10.000s | N/A | N/A | P01=0.0003, P02=0.0004, P03=0.0009, P04=0.0000, P05=0.0000, P06=0.1335, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.0016, P10=2.2004, P11=2.2013, P12=127.7563, P12_agent_process=100.5162, P12_ppocr_worker_process=127.7563 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2982 | 0 | 2982 | 0 |
| blarglike | 2297 | 0 | 2297 | 0 |
| cavebots | 1465 | 0 | 1465 | 0 |
| off_line | 1654 | 0 | 1654 | 0 |
