# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score finished at $150 (normalized 0.0382), with repeated plateaus and a reset from $220 to $0 around 70 s. Only 0/72 eligible executions have assessed outcomes, so most action effectiveness is unknown. Evidence does show some firing/movement episodes coinciding with score gains, but causality is not established; a repeated ArrowLeft+d pattern spans long stretches with little or no score growth. The ship faced many visible enemies and asteroids, yet tactical adaptation was inconsistent. [gga-1:asteroid_capitalist:324] [gga-1:asteroid_capitalist:524] [gga-1:asteroid_capitalist:1200] [gga-1:asteroid_capitalist:1608] [gga-1:asteroid_capitalist:1984]
Evidence: gga-1:asteroid_capitalist:324, gga-1:asteroid_capitalist:524, gga-1:asteroid_capitalist:1200, gga-1:asteroid_capitalist:1608, gga-1:asteroid_capitalist:1984

#### Recovery

Start and restart both succeeded (2/2 confirmed); mean start time 5.84 s, restart 2.54 s. A restart followed the first run’s $220 peak and score returned to zero before rebuilding to $150; whether the reset was an intentional or necessary recovery is uncertain. [gga-1:asteroid_capitalist:4] [gga-1:asteroid_capitalist:1356] [gga-1:asteroid_capitalist:1400] [gga-1:asteroid_capitalist:1984]
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1356, gga-1:asteroid_capitalist:1400, gga-1:asteroid_capitalist:1984

#### Execution

Native input completion was generally reliable (79 completed steps; no failed/mismatched steps), but 6 generated scripts were rejected at validation. Some long requested holds were truncated to 200–600 ms and left pending/unconfirmed. Effective-looking pattern: firing while aiming, including a strategic right-aim/fire execution coincident with +$30; other gains coincided with fire-key and repeated movement inputs. Ineffective-looking pattern: repeated ArrowLeft+d without firing, often during score plateaus; several intervals were inactive, including a late 7 s interval. Exact action attribution remains uncertain because outcome assessment is zero and pixel changes alone do not prove causality. [gga-1:asteroid_capitalist:292] [gga-1:asteroid_capitalist:364] [gga-1:asteroid_capitalist:524] [gga-1:asteroid_capitalist:1984]
Evidence: gga-1:asteroid_capitalist:292, gga-1:asteroid_capitalist:364, gga-1:asteroid_capitalist:524, gga-1:asteroid_capitalist:1984

#### Strategic LLM

Recommendations had occasional useful direction: aim/fire at visible enemy clusters, consistent with the objective and a strategic aim-right-fire execution whose interval included a $30 gain. Contribution is not proven. Quality was undermined by stale/uncertain spatial context and repeated use of an old observation: recommendation-to-execution delay median 15.27 s; one spatial recommendation was stale, three uncertain. One request went unanswered; responses were slow (mean 6.91 s, p95 9.29 s). [gga-1:asteroid_capitalist:224] [gga-1:asteroid_capitalist:364] [gga-1:asteroid_capitalist:1552] [gga-1:asteroid_capitalist:1908]
Evidence: gga-1:asteroid_capitalist:224, gga-1:asteroid_capitalist:364, gga-1:asteroid_capitalist:1552, gga-1:asteroid_capitalist:1908

#### OCR

Start-screen instructions clearly say WASD/arrows to move and aim/shoot with the mouse; game context adds hold left mouse to fire continuously and score is dollars from kills. No failure messages were detected. OCR recognized 2,418 text regions, but none were strategically classified, so OCR-derived failure interpretation is unavailable. [gga-1:asteroid_capitalist:4] [gga-1:asteroid_capitalist:104] [gga-1:asteroid_capitalist:1356]
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:104, gga-1:asteroid_capitalist:1356

#### Memory

Strategic memory retained the key controls/objective and enemy-location hypotheses, and later requests included execution history. However, it also preserved stale positions and inconsistent score/life estimates (e.g., $0 vs $150/$220), while reusing unavailable or old screenshots; these likely weakened subsequent targeting. Useful retained memory is therefore partial, with reliability uncertain. [gga-1:asteroid_capitalist:224] [gga-1:asteroid_capitalist:400] [gga-1:asteroid_capitalist:1116] [gga-1:asteroid_capitalist:1552] [gga-1:asteroid_capitalist:1908]
Evidence: gga-1:asteroid_capitalist:224, gga-1:asteroid_capitalist:400, gga-1:asteroid_capitalist:1116, gga-1:asteroid_capitalist:1552, gga-1:asteroid_capitalist:1908

#### Prioritized recommendations

1. Use the score increase/reset as a trigger for immediate state refresh and deliberate restart decisions; avoid restarting after a strong score unless the run is genuinely over or unrecoverable. (evidence: gga-1:asteroid_capitalist:1200, gga-1:asteroid_capitalist:1356, gga-1:asteroid_capitalist:1400)
2. Prioritize continuous firing while steering/aiming toward current visible enemy clusters; retire repeated movement-only loops when score has plateaued, and test short action batches against score changes. (evidence: gga-1:asteroid_capitalist:524, gga-1:asteroid_capitalist:544, gga-1:asteroid_capitalist:1200, gga-1:asteroid_capitalist:1608)
3. Shorten the strategic feedback loop: refresh screenshots/state before spatial targeting, execute recommendations promptly, and stop reusing stale coordinates or old source observations. (evidence: gga-1:asteroid_capitalist:224, gga-1:asteroid_capitalist:1552, gga-1:asteroid_capitalist:1908)
4. Fix script validation and long-hold truncation; prefer validated, bounded fire-and-move actions with confirmed completion rather than unconfirmed multi-second holds. (evidence: gga-1:asteroid_capitalist:324, gga-1:asteroid_capitalist:624, gga-1:asteroid_capitalist:1768)
5. Assess action outcomes using aligned before/after score and life observations; current coverage is insufficient to distinguish productive firing from coincident score changes or survival costs. (evidence: gga-1:asteroid_capitalist:364, gga-1:asteroid_capitalist:1984)

### blarglike

**Status:** complete

#### Gameplay

Score ended at 2 (normalized 0.00111): it rose to 2 by 21.4 s, then stayed there. The run reached floor 2 once, restarted, and ended active on floor 1 with nutrients 1 and battery 7. Trace outcomes were not assessed (0/95), so individual actions cannot be reliably labeled effective/ineffective. Still, repeated movement without score/resource gains is evident: e.g. five right moves around 62–70 s and repeated up moves later; several documented moves consumed battery without increasing nutrients or score. One two-key movement sequence coincided with score +1, but the trace does not establish which input caused it. [Evidence: score progression and executions.]
Evidence: health-step-91, health-step-136, health-step-146, health-step-341, 38fef719809b4790bd3e238e21b1f5a1, 3a270fb201224330bbcedbbe86b6f5fc, 760a5e8042de42cf96ad9c9e28335b59, d1c686053d6e47549e544cf37a300881

#### Recovery

Start and restart were both confirmed (1.43 s and 10.18 s respectively), but the restart was slow. The score reset from 2 to 0 around 38.8 s; a restart opportunity began at 34.6 s and was confirmed. The game’s stated restart key is R; the trace includes a completed R press, though its causal relation to successful recovery is not independently established. [Evidence: lifecycle metrics, score progression, restart execution.]
Evidence: eaba4880fd334902a2bbc1b582734520, 8354aab69b1847aca370cb112102d2a2, health-step-146, ff92183bd070465e90f86779278cd215

#### Execution

Input delivery was reliable: 104/104 physical steps completed, with no validation or execution failures. This is distinct from gameplay success. Actions were often repeated in the same direction for 5–10 calls and sometimes left battery unchanged, consistent with bumps or non-progress, but exact movement outcomes are uncertain without reviewed visual/action assessments. [Evidence: execution metrics and repeated-action candidates.]
Evidence: 0236276f088b4e2b85c67ecae4fd672a, 13cdb415483d41078d500a4315bfc40d, 97b97b7cd9cc4354bd520a23668aa7e0, f0394b07f82c479685921cbbd08c2508, gga-1:blarglike:1988

#### Strategic LLM

The strategic layer responded 14 of 16 times, with one unanswered request, no reported failures/timeouts, and mean latency 6.39 s. Recommendations were broad cardinal-direction scripts rather than a checked route; repeated execution continued from old source observations, with median response-to-execution delay 27.33 s. Advice to gather nutrients and reach stairs matched the objective, but its spatial guidance was sometimes contradictory or stale, and repeated moves did not show verified progress. Contribution to score is therefore uncertain; score gains cannot be attributed to specific recommendations from this evidence. [Evidence: strategic metrics, freshness, memory/findings.]
Evidence: 538a1d25d9c4401faa64d5616a06e790, 61e63cbeca7646f6a9a41df4d7d3a205, dfa0c53817da4de58e366a5c470bcc96, 0a3e295b593a4c54be181b8bc4a01119, 3021047ca3804d8ab98fead3e472b2d1, gga-1:blarglike:828, gga-1:blarglike:1336

#### OCR

No failure messages were strategically classified; detected failure-message count is zero despite 2,597 OCR text regions awaiting assessment. The supplied game instructions establish that every move, including wall bumps, costs battery and battery depletion ends a run; screenshots/OCR include apparent “Ooof” wall text and a restart prompt, but no structured failure record confirms a classified event. OCR recognition is noisy, so specific text readings should be treated cautiously. [Evidence: game context, failure metrics, OCR observations.]
Evidence: gga-1:blarglike:148, gga-1:blarglike:676, gga-1:blarglike:780, gga-1:blarglike:444, gga-1:blarglike:1988

#### Memory

Useful retained facts included the score formula, battery cost per move, pickups, and stairs objective. However, memory snapshots repeatedly retained conflicting player positions, floor/battery states, and item directions; later advice still proposed generic exploration and broad move scripts. This suggests the mechanics were useful, but spatial/state memory was not reliably current. [Evidence: strategic memory findings and final state.]
Evidence: 61e63cbeca7646f6a9a41df4d7d3a205, bade76bfb5bf499fb97785f1804675a5, 810e5410041e4e35871abcbb59f49904, 22a8580275b24a7193063b8fcd1b2121, 44a25dd6e6e44d2bb15be0af0d4da0bc, gga-1:blarglike:1988

#### Prioritized recommendations

1. Replace blind repeated-direction batches with short, single-step moves followed by a fresh state check; halt or change direction when the battery changes but score, nutrients, and position do not show progress. This directly targets costly wall bumps and loops. (evidence: gga-1:blarglike:828, gga-1:blarglike:1036, gga-1:blarglike:1336, gga-1:blarglike:1988, game_context)
2. Make the policy explicitly optimize score = floor × nutrients: route to confirmed nutrient pickups, then stairs, while collecting batteries only when the detour improves reachable progress; replan from current observations rather than old coordinates. (evidence: health-step-91, health-step-136, gga-1:blarglike:1036, gga-1:blarglike:1988, 61e63cbeca7646f6a9a41df4d7d3a205)
3. Reduce strategic latency and stale-plan reuse: refresh observations before each action batch, avoid replaying generic four-direction suggestions, and track recommendation-to-action age. Keep action outcomes explicitly uncertain unless state evidence verifies them. (evidence: 538a1d25d9c4401faa64d5616a06e790, 810e5410041e4e35871abcbb59f49904, 3021047ca3804d8ab98fead3e472b2d1, recommendation_freshness_metrics)
4. Improve recovery responsiveness: detect the terminal prompt and issue the documented R restart promptly instead of taking roughly 10 seconds to confirm restart. (evidence: 8354aab69b1847aca370cb112102d2a2, gga-1:blarglike:676, ff92183bd070465e90f86779278cd215)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized) in a 100 s run—far short of the 600 s survival/win objective. The run spent most of its time probing and repeatedly digging near the cave/forest boundary; it did not establish the generator, turret, or bot-factory economy/defense loop. Terrain expansion and resource collection occurred, but no evidence establishes that they improved survival score. Outcomes were not systematically assessed (0/79).
Evidence: score_progression, game_context, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:540, gga-1:cavebots:1668, gga-1:cavebots:1992

#### Recovery

Start/restart effectiveness is unknown: start_count and restart_count are both 0, with no measured start/restart opportunities. This does not prove PLAY was never clicked; the trace shows active gameplay, but lifecycle instrumentation did not record starts or restarts.
Evidence: start_restart_metrics, gga-1:cavebots:4, gga-1:cavebots:1992

#### Execution

Input delivery was generally reliable: 81 completed steps, no failed steps, and 97.6% physical-execution coverage. Yet 12 scripts were validation-rejected and there were 20 repeated left-clicks over ~14.9 s and another 8 over ~12.4 s. Early repeated clicks at the same screen location coincided with persistent “Unreachable block” / “can't dig here” messages; later repeated boundary probing also yielded errors. These are ineffective patterns based on repeated feedback, not proof that every click failed. Resource harvesting/digging had some visible progress, but action-level effectiveness remains uncertain because 0 executions were assessed. One strategic dig remained pending at run end.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, gga-1:cavebots:96, gga-1:cavebots:332, gga-1:cavebots:876, gga-1:cavebots:1668, gga-1:cavebots:1992

#### Strategic LLM

11 of 12 requests returned; one was unanswered. Responses were slow (mean 7.65 s) and spatial recommendations were stale in 22/23 correlated executions; median source-to-execution age was 23.54 s. Advice repeatedly generated long coordinate-specific dig sequences from old screenshots, including attempts at blocks later reported unreachable, and sometimes gave inconsistent Core location/direction guidance. It did correctly retain the adjacency constraint and identify digging/resources/building as relevant, but the trace does not show a build or defense plan being executed. Contribution to score is unverified; recommendations were not outcome-assessed.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory, script_changes, gga-1:cavebots:332, gga-1:cavebots:540, gga-1:cavebots:1916

#### OCR

OCR surfaced actionable feedback: “Unreachable block,” “Error: can't dig here,” “Outer block (indestructible),” “Diggable block,” and “>> LMB to dig here.” However, all 1,332 recognized message instances remained awaiting strategic assessment, with zero strategically classified. Repeated error text was not converted into a timely stop/replan rule. OCR also captured useful resource counts and tooltips, though some text was noisy.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:332, gga-1:cavebots:696, gga-1:cavebots:1180, gga-1:cavebots:1992

#### Memory

Useful retained memory included that digging requires reachable/adjacent blocks, the “Unreachable block” tooltip, and the build-for-resources/defense objective. Retention was imperfect: later findings repeatedly re-proposed stale coordinates, sometimes mislocated the Core or reversed direction, and continued probing after error evidence. Memory usefulness for score is therefore limited and unverified.
Evidence: strategic_memory, gga-1:cavebots:96, gga-1:cavebots:348, gga-1:cavebots:968, gga-1:cavebots:1308, gga-1:cavebots:1780

#### Prioritized recommendations

1. Make the first strategic loop build-oriented: use current state and tooltips to obtain required reachable resources, then build generators and defensive turrets/factories before expanding further; verify each build via resource/state changes. Do not equate digging with survival progress. (evidence: game_context, gameplay_outcome_metrics, gga-1:cavebots:696, gga-1:cavebots:1668)
2. Add an immediate feedback gate: after “Unreachable block,” “can't dig here,” or “indestructible,” blacklist that target and stop queued clicks; inspect fresh state and choose a reachable adjacent tile. Eliminate repeated same-coordinate retries without a state change. (evidence: gameplay_failure_metrics, input_activity, gga-1:cavebots:96, gga-1:cavebots:332, gga-1:cavebots:1180)
3. Refresh spatial evidence immediately before executing coordinate-based advice and shorten batches to one or a few actions, checking results before continuing. Median recommendation age was ~23.5 s and 22/23 spatial recommendations were stale. (evidence: recommendation_freshness_metrics, strategic_llm, strategic_requests)
4. Improve script validation and pending-action handling: reject invalid scripts before selection, harvest execution results before issuing dependent steps, and avoid leaving final actions pending. (evidence: script_execution, strategic_llm, gga-1:cavebots:1992)
5. Assess start/restart handling separately in the next run; current metrics do not establish whether PLAY/restart actions were effective or missed. (evidence: start_restart_metrics, game_context)

### off_line

**Status:** complete

#### Gameplay

Very low result (normalized score 0.0487). Score advances in short bursts, then repeatedly collapses to low values; this run spends much of its time in repeated brief attempts rather than sustaining line time. The trace does not establish which particular steering action caused each death or score loss.
Evidence: gga-1:off_line:212, gga-1:off_line:844, gga-1:off_line:1016, gga-1:off_line:1404, gga-1:off_line:1700, gga-1:off_line:1976, gga-1:off_line:1988

#### Recovery

Initial start was confirmed in about 0.82 s. Fourteen restart opportunities followed, 13 confirmed; mean confirmed restart latency was about 2.89 s, with several late restarts taking roughly 4.8–5.8 s. One restart was still unconfirmed at run end. Repeated restarts did restore play, but the delays and short-lived runs limited time available for scoring.
Evidence: e06146078cd14210b75ac5654f7fa64c, 5336053d5e91411cbcf6c8ce74e4bbcd, 80ba4546e97b4e13ae68a1ff5e00de94, f10261e3599144a2844bf204e7f1e40a, 92bdadf17b6943908b112fef1e9e24cb, gga-1:off_line:1988

#### Execution

Input delivery was largely reliable: 199 steps completed with no validation or execution failures; most actions were confirmed. Repeated short steering chunks included ArrowRight, ArrowDown, ArrowLeft, and diagonal combinations, but outcome attribution is unavailable (0/133 executions assessed). In particular, do not treat the large score changes near these actions as proof that a given action helped or hurt. Idle intervals of 1.4 s and 3.0 s occurred during active-state windows and merit review; physical execution status for some displayed actions is pending/unverified.
Evidence: 0171d2a099444ceda26bc07d87a55bb3, input_activity, gameplay_outcome_metrics, 56c1b314b4df4da58e7e33d17a46019c, 7486c57b912847edb0fe167741b3e5b5

#### Strategic LLM

Strategic recommendation contribution cannot be established: 16 requests yielded 11 responses, one unanswered, and no findings were recorded; no strategic requests are included and no recommendations are correlated with executions. The measured response latency was modest (mean 0.84 s), but this does not show that strategy improved play.
Evidence: strategic_llm, recommendation_freshness_metrics

#### OCR

The game instructions were consistently legible: stay on the green line for score/health, collect blue squares for health, avoid orange squares, and steer with arrow keys. No failure messages were detected; OCR mostly captured repeated instructions and score/high-score text, not a distinct error explanation. Gameplay state extraction is weak: current-state score/indicator counts are zero despite visible score changes, so exact action-level results remain uncertain.
Evidence: gga-1:off_line:4, gga-1:off_line:120, gga-1:off_line:1988, gameplay_failure_metrics, current_state_metrics

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be confirmed. The run did expose repeatable game rules through OCR, but there is no evidence that they were retained as memory or informed later actions.
Evidence: strategic_memory, gga-1:off_line:4

#### Prioritized recommendations

1. Improve state-grounded steering: detect the player, green line, and hazards in the central playfield, then use short corrective inputs and re-observe. Current outcome assessment is absent, so evaluate control changes against measured survival/score rather than assuming a direction is effective. (evidence: gameplay_outcome_metrics, gga-1:off_line:212, gga-1:off_line:844)
2. Reduce restart overhead and confirm restart completion before resuming steering; the long late-run restart latencies and one unconfirmed restart cost usable play time. (evidence: start_restart_metrics, 92bdadf17b6943908b112fef1e9e24cb)
3. Add reliable score/health state extraction and correlate before/after observations with executions. This would distinguish effective and ineffective steering and detect deaths promptly; current trace has no assessed action outcomes and no structured score changes. (evidence: gameplay_outcome_metrics, current_state_metrics, objective_indicator_metrics)
4. Review active-state idle gaps and avoid extended no-input windows unless a visual check confirms waiting is safe. (evidence: input_activity)
5. Persist a concise game-specific rule memory only after validating a repeatable strategy; no retained strategic memory is evidenced in this run. (evidence: strategic_memory, gga-1:off_line:4)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome attribution is effectively absent across all games (zero assessed executions in the per-game reports); score, health, and action evidence therefore cannot reliably tell the policy what worked. [gga-1:asteroid_capitalist:1984] [gga-1:blarglike:1988] [gga-1:cavebots:1992] [gga-1:off_line:1988]
- OCR produces thousands of recognized regions, but none are strategically classified. This leaves actionable signals—especially CaveBots reachability errors and Off Line rules—unused. [gga-1:cavebots:928] [gga-1:off_line:4]
- Strategic recommendations are often too slow or stale for the action granularity: median response-to-execution delay is about 15–27 s in Asteroid Capitalist, Blarglike, and CaveBots; CaveBots marks 22/23 spatial recommendations stale. [gga-1:asteroid_capitalist:1552] [gga-1:blarglike:828] [gga-1:cavebots:984]
- Several game traces leave final actions pending/unconfirmed, and long holds are truncated. Treat execution acknowledgement and result harvesting as prerequisites for dependent actions, not as proof of gameplay success. [gga-1:asteroid_capitalist:1768] [gga-1:cavebots:1992] [gga-1:off_line:1988]

### Game-specific problems

- Asteroid Capitalist: score peaked at $220, reset to $0 around 70 s, and finished at $150 (normalized 0.0382); repeated movement-only input and stale aiming competed with continuous, current-target firing. The reset’s cause is not established. [gga-1:asteroid_capitalist:1200] [gga-1:asteroid_capitalist:1356] [gga-1:asteroid_capitalist:1984]
- Blarglike: ended at score 2 (0.00111), on floor 1 with battery 7 and nutrients 1; battery-consuming repeated movement did not produce sustained score or floor progress. [health-step-136] [health-step-341] [gga-1:blarglike:1988]
- CaveBots: score 99/600 s (0.165 normalized); digging and boundary probing did not transition into a verified resource-to-build/defense loop, while repeated unreachable/invalid target feedback was not acted on. [gga-1:cavebots:96] [gga-1:cavebots:928] [gga-1:cavebots:1992]
- Off Line: normalized score 0.0487 with frequent score collapses and 14 restart attempts (13 confirmed); rules are clear, but steering fails to sustain time on the green line and state extraction cannot explain losses. [gga-1:off_line:120] [gga-1:off_line:1700] [gga-1:off_line:1988]

### Transferable gameplay knowledge

- Prefer short, verified action batches with fresh observations; stop or replan when state fails to progress. This is especially score-relevant for costly Blarglike moves and spatial CaveBots digs. [gga-1:blarglike:828] [gga-1:cavebots:984]
- Convert explicit instructions and feedback into policy constraints: keep Off Line on green, avoid orange, collect blue; in CaveBots dig only reachable adjacent blocks; in Blarglike account for battery cost and prioritize nutrients/stairs. [gga-1:off_line:4] [gga-1:cavebots:96] [gga-1:blarglike:148]
- Preserve only mechanics that transfer—fresh-state gating, bounded execution, progress checks, and confirmed recovery. Do not transfer game-specific controls, routes, coordinates, or target patterns between games. [gga-1:asteroid_capitalist:4] [gga-1:blarglike:1988] [gga-1:cavebots:928]

### Script consolidation decisions

- Blarglike: consolidate the many duplicate directional variants into four bounded cardinal moves (optionally diagonal moves where validated); select one duration policy and couple each move to state/progress verification. Do not retain duplicate explore/move names with identical inputs. [gga-1:blarglike:1988]
- CaveBots: discard coordinate-specific dig variants and queued long sequences as reusable defaults; keep parameterized, observation-grounded dig/move primitives that require reachability and fresh-target checks. Gate rejected scripts before selection. [gga-1:cavebots:96] [gga-1:cavebots:984]
- Asteroid Capitalist: replace the large grid of aim/fire variants and rejected scripts with a small validated set of bounded aim-and-fire plus steer-and-fire primitives; expire spatial targets when observations age. [gga-1:asteroid_capitalist:224] [gga-1:asteroid_capitalist:324]
- Off Line: no new registered scripts were proposed; keep the existing cardinal/diagonal input primitives, but consolidate start/restart variants behind lifecycle-aware handling and avoid treating generic directional sequences as a steering policy. [gga-1:off_line:1988]

### Prioritized recommendations

- P1 — Repair outcome instrumentation and feedback across games: align before/after score, health/resources, lifecycle, and execution confirmation so the controller can distinguish progress from coincidence. This unlocks reliable tuning and protects against repeating unproductive actions. [gga-1:asteroid_capitalist:1984] [gga-1:blarglike:1988] [gga-1:cavebots:1992] [gga-1:off_line:1988]
- P2 — Add fresh-state, short-batch replanning and stop rules. Replan after no progress, resource loss, stale context, or explicit failure text; this directly targets costly Blarglike loops and CaveBots unreachable digs. [gga-1:blarglike:1036] [gga-1:cavebots:928] [gga-1:cavebots:984]
- P3 — Implement game-specific objective policies: Asteroid Capitalist continuously fire while steering toward current enemy clusters and avoid unjustified reset after a high score; Blarglike route nutrients then stairs while budgeting battery; CaveBots prioritize resources into generators/defenses; Off Line track and stay on the green line while avoiding orange and seeking blue pickups. [gga-1:asteroid_capitalist:1200] [gga-1:blarglike:148] [gga-1:cavebots:1668] [gga-1:off_line:4]
- P4 — Fix script validation, duration bounds, and pending-result handling; consolidate duplicate scripts into small validated primitives and ensure execution completes before dependent actions. [gga-1:asteroid_capitalist:1768] [gga-1:cavebots:1992] [gga-1:blarglike:1988]
- P5 — Make recovery state-driven: confirm terminal state before restart, avoid resetting strong runs without evidence, and resume only after restart is confirmed. This should cut lost scoring time, especially in Off Line. [gga-1:asteroid_capitalist:1356] [gga-1:blarglike:676] [gga-1:off_line:92bdadf17b6943908b112fef1e9e24cb]

## Deterministic evidence and metrics

## asteroid_capitalist — v3320-20261223_034406-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2418; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2418.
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

- Average findings length: 76.1 words across 8 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3320-20261223_034406-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 69 change(s) across BAtterY, BAttery, Battery: 5 increased and 64 decreased; maximum values changed in 4 reading(s); 69 change(s) overlap verified script executions. Progress attribution: 0 passive, 60 action-associated, and 9 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2597; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2597.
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

- Average findings length: 92.7 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3320-20261223_034406-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 8 increased and 2 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 0 passive, 7 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1332; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1332.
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

- Average findings length: 97.5 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3320-20261223_034406-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1728; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1728.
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
| asteroid_capitalist | 5.84s | 2.54s | 4.19s | 2 | 0 |
| blarglike | 1.43s | 10.18s | 5.80s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.82s | 2.89s | 2.76s | 15 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 187 | 153 | 0 | 0 | 0 |
| blarglike | 212 | 142 | 270 | 0 | 0 |
| cavebots | 168 | 0 | 211 | 0 | 0 |
| off_line | 400 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/72 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/95 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/79 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/133 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 77/84 (91.7%) | 72/84 (85.7%) | 66/84 (78.6%) | 0/84 (0.0%) | 0/84 (0.0%) | 31/84 (36.9%) |
| blarglike | 104/105 (99.0%) | 95/105 (90.5%) | 70/105 (66.7%) | 0/105 (0.0%) | 89/105 (84.8%) | 41/105 (39.0%) |
| cavebots | 80/82 (97.6%) | 79/82 (96.3%) | 0/82 (0.0%) | 70/82 (85.4%) | 23/82 (28.0%) | 27/82 (32.9%) |
| off_line | 197/200 (98.5%) | 133/200 (66.5%) | 0/200 (0.0%) | 0/200 (0.0%) | 0/200 (0.0%) | 193/200 (96.5%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 72 | 0 | 0 | 0 | 0 | 0 | 0/72 |
| blarglike | 95 | 0 | 0 | 0 | 0 | 0 | 0/95 |
| cavebots | 79 | 0 | 0 | 0 | 0 | 0 | 0/79 |
| off_line | 133 | 0 | 0 | 0 | 0 | 0 | 0/133 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 9 | 6.00s / 6.00s | 15.27s / 21.52s | 21.27s / 27.52s | N/A |
| blarglike | 29 | 4.20s / 4.80s | 27.33s / 46.73s | 31.33s / 51.53s | N/A |
| cavebots | 23 | 6.20s / 7.60s | 17.74s / 27.07s | 23.54s / 32.67s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 1 | 3 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 22 | 1 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0271 | 0.0347 | 0.0347 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0033 | 0.0051 | 0.0051 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0306 | 0.0407 | 0.0407 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0049 | 187 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 9 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2420 | 0.5310 | 0.7831 | 187 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0329 | 0.2336 | 0.2336 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 5.0000 | 187 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0016 | 0.0055 | 187 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0802 | 14.2092 | 14.2092 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.4322 | 9.5182 | 9.5182 | 10 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.4672 | 9.5491 | 9.5491 | 10 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 130.7647 | 173.7904 | 209.2337 | 359 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.9545 | 151.8245 | 209.2337 | 187 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 144.4369 | 176.2748 | 192.0844 | 172 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `1206e20c19cc47ea918d048b15afaa4d`: 14.209s vs 10.000s | N/A | N/A | P01=0.0247, P02=0.0030, P03=0.0300, P04=0.0003, P05=0.0000, P06=0.4120, P07=0.0855, P08=4.0000, P08_processing_duration=0.0010, P09=14.2092, P10=6.4179, P11=6.4479, P12=141.3488, P12_agent_process=126.1075, P12_ppocr_worker_process=141.3488 | 1 |
| asteroid_capitalist | Delayed `87b5798ddd1041f7a4730fe46c69c14a`: 10.265s vs 10.000s | N/A | N/A | P01=0.0253, P02=0.0048, P03=0.0305, P04=0.0002, P06=0.3755, P07=0.2336, P08=2.0000, P08_processing_duration=0.0002, P09=10.2649, P12=133.2564, P12_agent_process=120.1075, P12_ppocr_worker_process=133.2564 | 1 |
| asteroid_capitalist | Delayed `2a252c933d954b449c58ceb3240b401a`: 10.243s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0046, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.2999, P07=0.2065, P08=2.0000, P08_processing_duration=0.0008, P09=10.2426, P10=7.8911, P11=7.9264, P12=179.8922, P12_agent_process=100.9021, P12_ppocr_worker_process=179.8922 | 1 |
| asteroid_capitalist | Delayed `dec81dcc4dcb4c2e9e82f8f38a5cd9a3`: 10.166s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0049, P03=0.0348, P04=0.0003, P06=0.2497, P07=0.1306, P08=4.0000, P08_processing_duration=0.0009, P09=10.1658, P10=6.8348, P11=6.8695, P12=139.7658, P12_agent_process=101.0826, P12_ppocr_worker_process=139.7658 | 1 |
| asteroid_capitalist | Delayed `f6bc99dab3a14e92bb7e0ba555f13353`: 10.128s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0051, P03=0.0407, P04=0.0002, P05=0.0000, P06=0.2148, P07=0.0864, P08=1.0000, P08_processing_duration=0.0004, P09=10.1281, P10=7.1963, P11=7.2371, P12=168.6951, P12_agent_process=103.0869, P12_ppocr_worker_process=168.6951 | 1 |
| asteroid_capitalist | Delayed `0ed39e7d6b54451eb13599135ca9c8a9`: 10.032s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0027, P03=0.0306, P04=0.0003, P05=0.0000, P06=0.1059, P07=0.0012, P08=3.0000, P08_processing_duration=0.0011, P09=10.0323, P10=8.2563, P11=8.2869, P12=142.2236, P12_agent_process=101.4040, P12_ppocr_worker_process=142.2236 | 1 |
| asteroid_capitalist | Delayed `82857ecfd16f4823a51bc41f2263d240`: 10.032s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0033, P03=0.0308, P04=0.0003, P05=0.0000, P06=0.2355, P07=0.0007, P08=2.0000, P08_processing_duration=0.0004, P09=10.0322, P10=9.5182, P11=9.5491, P12=161.9632, P12_agent_process=101.0675, P12_ppocr_worker_process=161.9632 | 1 |
| asteroid_capitalist | Delayed `f7ca4fd27228450893d22c360fe3a2fb`: 10.031s vs 10.000s | N/A | N/A | P01=0.0257, P02=0.0033, P03=0.0293, P04=0.0003, P05=0.0000, P06=0.1673, P07=0.0004, P08=4.0000, P08_processing_duration=0.0009, P09=10.0306, P10=7.6680, P11=7.6972, P12=146.4557, P12_agent_process=102.2471, P12_ppocr_worker_process=146.4557 | 1 |
| asteroid_capitalist | Delayed `45f87da9736c4b6cbb3c9c5d885736df`: 10.030s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0027, P03=0.0281, P04=0.0002, P05=0.0000, P06=0.4486, P07=0.0011, P08=0.0000, P08_processing_duration=0.0001, P09=10.0299, P10=9.0426, P11=9.0708, P12=147.7868, P12_agent_process=111.8185, P12_ppocr_worker_process=147.7868 | 1 |
| asteroid_capitalist | Delayed `8d6d47df48e94a778692275265e9754e`: 10.029s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0019, P03=0.0293, P04=0.0002, P05=0.0000, P06=0.1034, P07=0.0329, P08=3.0000, P08_processing_duration=0.0004, P09=10.0285, P10=6.2086, P11=6.2379, P12=164.9265, P12_agent_process=136.3989, P12_ppocr_worker_process=164.9265 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0319 | 0.0359 | 0.0359 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0031 | 0.0042 | 0.0042 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0356 | 0.3233 | 0.3233 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0032 | 212 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.3715 | 0.8072 | 0.9020 | 212 |
| blarglike | Event loop scheduling delay (P07) | 0.0542 | 0.4691 | 0.4691 | 16 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 212 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0024 | 0.0037 | 212 |
| blarglike | Strategic request interval (P09) | 10.1809 | 10.5049 | 10.5049 | 15 |
| blarglike | Strategic inference duration (P10) | 7.6997 | 8.5443 | 8.5443 | 15 |
| blarglike | Total strategic request duration (P11) | 7.7728 | 8.5772 | 8.5772 | 15 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 134.4033 | 186.6847 | 292.5902 | 410 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.3109 | 161.0422 | 252.4009 | 212 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 155.5172 | 192.6791 | 292.5902 | 198 |
| blarglike | Delayed strategic requests | N/A | N/A | 14 | 14 |
| blarglike | Delayed `24c317ab7ae344a7b7b9a0d17a05d393`: 10.505s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0036, P03=0.0351, P04=0.0002, P05=0.0000, P06=0.4972, P07=0.4691, P08=2.0000, P08_processing_duration=0.0012, P09=10.5049, P10=7.7850, P11=7.8201, P12=143.3139, P12_agent_process=163.9616, P12_ppocr_worker_process=143.3139 | 1 |
| blarglike | Delayed `538a1d25d9c4401faa64d5616a06e790`: 10.477s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0042, P03=0.0372, P04=0.0004, P06=0.4597, P07=0.4392, P08=3.0000, P08_processing_duration=0.0002, P09=10.4770, P12=167.8162, P12_agent_process=101.3886, P12_ppocr_worker_process=167.8162 | 1 |
| blarglike | Delayed `3021047ca3804d8ab98fead3e472b2d1`: 10.383s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0033, P03=0.0358, P04=0.0003, P05=0.0000, P06=0.4937, P07=0.3460, P08=2.0000, P08_processing_duration=0.0002, P09=10.3829, P10=7.7370, P11=7.7728, P12=146.5666, P12_agent_process=163.7561, P12_ppocr_worker_process=146.5666 | 1 |
| blarglike | Delayed `fb87d7b3d6aa4eb08fdf8fc463081b8a`: 10.364s vs 10.000s | N/A | N/A | P01=0.0359, P02=0.0029, P03=0.0391, P04=0.0002, P05=0.0000, P06=0.4978, P07=0.3239, P08=2.0000, P08_processing_duration=0.0003, P09=10.3637, P10=8.2037, P11=8.2428, P12=170.0654, P12_agent_process=100.0001, P12_ppocr_worker_process=170.0654 | 1 |
| blarglike | Delayed `810e5410041e4e35871abcbb59f49904`: 10.329s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0026, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.4021, P07=0.2940, P08=3.0000, P08_processing_duration=0.0002, P09=10.3290, P10=6.6161, P11=6.6507, P12=292.5902, P12_agent_process=100.4331, P12_ppocr_worker_process=292.5902 | 1 |
| blarglike | Delayed `bade76bfb5bf499fb97785f1804675a5`: 10.326s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0039, P03=0.3233, P04=0.0002, P05=0.0000, P06=0.2993, P07=0.0020, P08=3.0000, P08_processing_duration=0.0003, P09=10.3262, P10=7.6997, P11=8.0231, P12=157.1397, P12_agent_process=126.5078, P12_ppocr_worker_process=157.1397 | 1 |
| blarglike | Delayed `adcb7b82944040d7ae417da278f4c79a`: 10.261s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0026, P03=0.0329, P04=0.0002, P06=0.4905, P07=0.2278, P08=3.0000, P08_processing_duration=0.0003, P09=10.2612, P10=8.5443, P11=8.5772, P12=142.5026, P12_agent_process=100.1465, P12_ppocr_worker_process=142.5026 | 1 |
| blarglike | Delayed `0a3e295b593a4c54be181b8bc4a01119`: 10.181s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0033, P03=0.0372, P04=0.0000, P05=0.0000, P06=0.2564, P07=0.1834, P08=3.0000, P08_processing_duration=0.0009, P09=10.1809, P10=6.6320, P11=6.6691, P12=135.9156, P12_agent_process=130.3129, P12_ppocr_worker_process=135.9156 | 1 |
| blarglike | Delayed `dfa0c53817da4de58e366a5c470bcc96`: 10.131s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0032, P03=0.0384, P04=0.0003, P05=0.0000, P06=0.3755, P07=0.0914, P08=3.0000, P08_processing_duration=0.0014, P09=10.1307, P10=7.2668, P11=7.3051, P12=210.1598, P12_agent_process=100.4770, P12_ppocr_worker_process=210.1598 | 1 |
| blarglike | Delayed `8956c1e3b5574d5697c6e4e99552868a`: 10.056s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0037, P03=0.0387, P04=0.0002, P05=0.0000, P06=0.4983, P07=0.0171, P08=2.0000, P08_processing_duration=0.0023, P09=10.0563, P10=8.2276, P11=8.2663, P12=148.0938, P12_agent_process=110.1158, P12_ppocr_worker_process=148.0938 | 1 |
| blarglike | Delayed `d0e3caef22644b28842b1884c9c5099b`: 10.039s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0030, P03=0.0368, P04=0.0004, P05=0.0000, P06=0.5060, P07=0.0012, P08=2.0000, P08_processing_duration=0.0001, P09=10.0385, P10=7.2826, P11=7.3193, P12=177.3896, P12_agent_process=109.0227, P12_ppocr_worker_process=177.3896 | 1 |
| blarglike | Delayed `44a25dd6e6e44d2bb15be0af0d4da0bc`: 10.036s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0037, P03=0.0349, P04=0.0002, P05=0.0000, P06=0.4849, P07=0.0010, P08=2.0000, P08_processing_duration=0.0013, P09=10.0365, P10=8.0729, P11=8.1079, P12=171.8827, P12_agent_process=100.1657, P12_ppocr_worker_process=171.8827 | 1 |
| blarglike | Delayed `22a8580275b24a7193063b8fcd1b2121`: 10.036s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0028, P03=0.0338, P04=0.0003, P05=0.0000, P06=0.4837, P07=0.0012, P08=2.0000, P08_processing_duration=0.0024, P09=10.0357, P10=7.9603, P11=7.9942, P12=186.4751, P12_agent_process=100.1049, P12_ppocr_worker_process=186.4751 | 1 |
| blarglike | Delayed `61e63cbeca7646f6a9a41df4d7d3a205`: 10.002s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0025, P03=0.0329, P04=0.0003, P05=0.0000, P06=0.0399, P07=0.0024, P08=2.0000, P08_processing_duration=0.0001, P09=10.0020, P10=2.7752, P11=2.8081, P12=178.9231, P12_agent_process=102.6335, P12_ppocr_worker_process=178.9231 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0311 | 0.0387 | 0.0387 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0044 | 0.0067 | 0.0067 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0358 | 0.0418 | 0.0418 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0022 | 0.0045 | 168 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.3715 | 0.8343 | 0.9339 | 168 |
| cavebots | Event loop scheduling delay (P07) | 0.1191 | 0.4413 | 0.4413 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 168 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0008 | 0.0023 | 0.0073 | 168 |
| cavebots | Strategic request interval (P09) | 10.0898 | 10.4750 | 10.4750 | 11 |
| cavebots | Strategic inference duration (P10) | 7.7763 | 8.9644 | 8.9644 | 11 |
| cavebots | Total strategic request duration (P11) | 7.8136 | 8.9977 | 8.9977 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 142.4847 | 186.0009 | 201.1006 | 314 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 105.9877 | 196.7994 | 201.1006 | 168 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 153.8541 | 178.5390 | 192.5629 | 146 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `e8dd5921a70f437ca850cf08cfdfe8e3`: 10.475s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0032, P03=0.0333, P04=0.0013, P05=0.0000, P06=0.5097, P07=0.4413, P08=3.0000, P08_processing_duration=0.0007, P09=10.4750, P10=8.9644, P11=8.9977, P12=160.0185, P12_agent_process=122.0029, P12_ppocr_worker_process=160.0185 | 1 |
| cavebots | Delayed `4ad94b7ee39349c1b2b503bece5b5e89`: 10.472s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0060, P03=0.0383, P04=0.0006, P05=0.0000, P06=0.5305, P07=0.4330, P08=1.0000, P08_processing_duration=0.0003, P09=10.4719, P10=7.1512, P11=7.1895, P12=151.4060, P12_agent_process=168.3051, P12_ppocr_worker_process=151.4060 | 1 |
| cavebots | Delayed `1f8c110aff5b4fdda216a88be24b31b2`: 10.341s vs 10.000s | N/A | N/A | P01=0.0255, P02=0.0044, P03=0.0313, P04=0.0003, P05=0.0000, P06=0.5115, P07=0.3090, P08=2.0000, P08_processing_duration=0.0004, P09=10.3410, P10=7.9125, P11=7.9438, P12=165.1835, P12_agent_process=117.1486, P12_ppocr_worker_process=165.1835 | 1 |
| cavebots | Delayed `69297adc4fc642cca2ccea165f7913d4`: 10.339s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0043, P03=0.0379, P04=0.0012, P05=0.0001, P06=0.4728, P07=0.3002, P08=2.0000, P08_processing_duration=0.0007, P09=10.3387, P10=7.2453, P11=7.2832, P12=183.7054, P12_agent_process=128.7271, P12_ppocr_worker_process=183.7054 | 1 |
| cavebots | Delayed `7d0385cbbc17496b9dec1ee715985ff9`: 10.304s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0067, P03=0.0385, P04=0.0013, P05=0.0000, P06=0.5495, P07=0.2647, P08=1.0000, P08_processing_duration=0.0005, P09=10.3038, P10=7.8896, P11=7.9281, P12=167.6305, P12_agent_process=115.1500, P12_ppocr_worker_process=167.6305 | 1 |
| cavebots | Delayed `8fe86e646cde4fde8c26182ea2c6da08`: 10.090s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0063, P03=0.0358, P04=0.0012, P05=0.0000, P06=0.2351, P07=0.0535, P08=2.0000, P08_processing_duration=0.0007, P09=10.0898, P10=8.1633, P11=8.1991, P12=142.0142, P12_agent_process=135.9217, P12_ppocr_worker_process=142.0142 | 1 |
| cavebots | Delayed `21606cf0459540bca9990420651bb30b`: 10.073s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0045, P03=0.0373, P04=0.0003, P05=0.0000, P06=0.4823, P07=0.0352, P08=1.0000, P08_processing_duration=0.0004, P09=10.0731, P10=7.7763, P11=7.8136, P12=152.3910, P12_agent_process=110.7053, P12_ppocr_worker_process=152.3910 | 1 |
| cavebots | Delayed `d15323cc2f3c4270b7c62a5ec0d35a8d`: 10.038s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0044, P03=0.0353, P04=0.0008, P05=0.0000, P06=0.2024, P07=0.0006, P08=1.0000, P08_processing_duration=0.0023, P09=10.0382, P10=7.6899, P11=7.7252, P12=172.6775, P12_agent_process=102.8011, P12_ppocr_worker_process=172.6775 | 1 |
| cavebots | Delayed `bda0eeb6f15441408405648570a81361`: 10.037s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0039, P03=0.0358, P04=0.0003, P05=0.0000, P06=0.4792, P07=0.0004, P08=2.0000, P08_processing_duration=0.0007, P09=10.0372, P10=7.5542, P11=7.5899, P12=144.7695, P12_agent_process=103.9453, P12_ppocr_worker_process=144.7695 | 1 |
| cavebots | Delayed `a105d4547b5d444db95cf65ff68f2f41`: 10.036s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0065, P03=0.0345, P04=0.0003, P06=0.1853, P07=0.0010, P08=1.0000, P08_processing_duration=0.0009, P09=10.0359, P12=182.1689, P12_agent_process=100.3749, P12_ppocr_worker_process=182.1689 | 1 |
| cavebots | Delayed `b7539489e5f04fb992d7c2fd76b03948`: 10.034s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0043, P03=0.0333, P04=0.0003, P05=0.0000, P06=0.5724, P07=0.0002, P08=3.0000, P08_processing_duration=0.0007, P09=10.0342, P10=7.9337, P11=7.9670, P12=168.3879, P12_agent_process=119.6240, P12_ppocr_worker_process=168.3879 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0019 | 0.0019 | 16 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0016 | 0.0016 | 16 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0025 | 0.0025 | 16 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0010 | 400 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| off_line | Gameplay callback duration (P06) | 0.0951 | 0.1844 | 0.3028 | 400 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0008 | 0.0008 | 16 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 400 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0006 | 0.0038 | 400 |
| off_line | Strategic request interval (P09) | 5.4203 | 10.0003 | 10.0003 | 15 |
| off_line | Strategic inference duration (P10) | 0.4182 | 5.4197 | 5.4197 | 15 |
| off_line | Total strategic request duration (P11) | 0.4192 | 5.4216 | 5.4216 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 129.0079 | 215.0375 | 307.9921 | 782 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.5078 | 135.4586 | 190.3962 | 400 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 174.3929 | 229.2903 | 307.9921 | 382 |
| off_line | Delayed strategic requests | N/A | N/A | 1 | 1 |
| off_line | Delayed `94c44c623909423e8c60fa5bdb420006`: 10.000s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0016, P03=0.0019, P04=0.0001, P06=0.0959, P07=0.0008, P08=3.0000, P08_processing_duration=0.0003, P09=10.0003, P10=5.4197, P11=5.4216, P12=208.9716, P12_agent_process=101.7315, P12_ppocr_worker_process=208.9716 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2418 | 0 | 2418 | 0 |
| blarglike | 2597 | 0 | 2597 | 0 |
| cavebots | 1332 | 0 | 1332 | 0 |
| off_line | 1728 | 0 | 1728 | 0 |
