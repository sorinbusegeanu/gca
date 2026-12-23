# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score remained $0 through 25.8s, climbed to $200 by 73.4s, then reset to $0 at 79.8s and ended at $10. Repeated fixed-direction movement/fire and stationary fire were interspersed with meaningful scoring, but the evidence does not prove which individual action caused most gains. Late play shows enemies still present and the ship near the edge; survival and sustained scoring were poor. Outcome attribution is weak: 0/68 executions assessed, despite partial score/pixel evidence coverage.
Evidence: health-step-81, health-step-91, health-step-216, health-step-236, stop-final, gga-1:asteroid_capitalist:960, gga-1:asteroid_capitalist:1980

#### Recovery

The initial Play start was confirmed after 6.25s; a restart opportunity began at 78.8s but is not confirmed complete, and no restart count is recorded. Score collapsed around 79.8s, yet subsequent evidence shows active play through the end, so the reset’s cause and whether restart recovered the run are uncertain. No detected failure messages; health/life tracking is incomplete, so the exact death/restart sequence cannot be established.
Evidence: 5b203801764d4b178f270c8eb7c2fdfa, 67778f0031304b4d91b5fb574639d57e, health-step-236, gga-1:asteroid_capitalist:1980

#### Execution

Tooling executed reliably (93 completed verified steps; no validation or execution failures). Early movement-only sequences and long repeated firing at fixed coordinates had mixed/unclear yield; some individual fire actions coincided with score increases (e.g., +10 at 29s, +10 at 31s, +30 at 64s), while prolonged right-fire periods often showed flat score. These are correlations, not proof of causation. The major execution defect is strategic scripts requesting 2–3s holds but being truncated into 200–600ms fragments; actual physical completion was frequently unconfirmed. Keep actions short, verify outcomes, and re-aim rather than blindly repeating stale coordinates.
Evidence: script_execution, 49b74491ec1b4cbdb4d37369104aabf2, 8dacbbdd34f44425978b874ab7f8b899, 63d8cae095064552a31689d40102f32a, 1f8b445191a14271b0300836580a8f16, dfe01b28e6de425c918d43bba1503d5b

#### Strategic LLM

Recommendations were generally on-objective (aim at enemy clusters while firing, maneuver to avoid hazards), but often generic, repetitive, and based on stale observations: response/action delays were about 7s/2.6s and one spatial recommendation had uncertain freshness. Recommendations were frequently not physically confirmed, and selected scripts were not shown to improve outcomes reliably. The 12 requests yielded 9 responses, with one HTTP 502 failure and one unanswered request. Strategic contribution to score is therefore uncertain and likely limited.
Evidence: strategic_llm, recommendation_freshness_metrics, 3f0e4343bc174c8898bb872f1fc306a7, 4595f6ddcce04f479bcaacb6167d0c92, 8acb0158dfed4a47bf8976

#### OCR

The title/menu instructions clearly state WASD or arrow movement and mouse aim/fire; game context also says hold left mouse to fire continuously and click Play after losing the last life. OCR captured the menu controls well, but in-game score/life readings were frequently noisy or absent. No failure messages were detected; 2,830 OCR-recognized regions remain awaiting strategic classification, so absence of failure text is not proof that no failure occurred.
Evidence: gga-1:asteroid_capitalist:4, 100, gameplay_failure_metrics, current_state_metrics

#### Memory

Persistent strategic memory was supplied across requests, including controls, score/lives, approximate ship/enemy locations, and prior action history. Its useful mechanics summary persisted, but location and tactical advice became stale as the player and enemy formations moved; some counts/positions also conflict across findings. Retained memory quality is therefore mixed; refresh positions and explicitly distinguish verified score/life values from uncertain OCR estimates.
Evidence: 250fd0683028483b8f477174bf93d8a4, a4aec53d698b424aabd8e578b8a32782, 4595f6ddcce04f479bcaacb6167d0c92, 3f0e4343bc174c8898bb872f1fc306a7

#### Prioritized recommendations

1. Make score changes the feedback signal: after each short aim-and-fire burst, read score and reposition/retarget if it stays flat; avoid repeated blind firing at one fixed point. Score peaked at $200 before collapsing to $10. (evidence: health-step-216, health-step-236, stop-final, 49b74491ec1b4cbdb4d37369104aabf2, 63d8cae095064552a31689d40102f32a)
2. Fix strategic action duration/confirmation: execute bounded, genuinely completed bursts (rather than requested multi-second actions truncated to a few hundred ms), then observe before continuing. This should make strategic advice testable and reduce stale-action repetition. (evidence: script_execution, dfe01b28e6de425c918d43bba1503d5b, 1f8b445191a14271b0300836580a8f16, f9bd9e7d3cd64d1aa6eac153748ab622)
3. Reduce strategy latency and refresh spatial state before selecting a target; favor the nearest current enemy cluster and avoid relying on positions from several seconds earlier. (evidence: recommendation_freshness_metrics, 3f0e4343bc174c8898bb872f1fc306a7, gga-1:asteroid_capitalist:1408)
4. Improve targeted OCR for score and lives, and assess execution outcomes against before/after score/life observations. Current evidence leaves all 68 eligible executions unassessed, limiting reliable learning about effective patterns. (evidence: gameplay_outcome_metrics, current_state_metrics, gameplay_failure_metrics)
5. Treat the 78.8s restart opportunity as unconfirmed; detect menu/death state explicitly and click Play only after confirming it, then verify resumed gameplay and score. (evidence: 67778f0031304b4d91b5fb574639d57e, gga-1:asteroid_capitalist:1980)

### blarglike

**Status:** complete

#### Gameplay

Score remained very low (raw 1; normalized 0.00111). The run repeatedly stayed on Floor 1, with score rising briefly to 2 and later returning to 1; there is no evidence of descending stairs. Resource trajectories and screenshots are consistent with wandering/backtracking rather than an efficient objective route, though exact tile outcomes are not fully assessed. Deterministic outcome assessment is absent (0/147 assessed), so label individual actions as effective/ineffective only where resource changes directly support it.
Evidence: gga-1:blarglike:604, gga-1:blarglike:796, gga-1:blarglike:1008, gga-1:blarglike:1596, gga-1:blarglike:1992

#### Recovery

One start and three restarts were all confirmed. Start averaged 2.37 s; restarts averaged 8.17 s, a substantial delay that consumed a 100 s episode. Restart key choice varied (including ArrowUp/ArrowLeft); supplied context says R restarts, so use R and verify the reset before resuming. The trace confirms lifecycle inputs completed, but does not establish whether the long recovery time was caused by key choice or other delays.
Evidence: 25dc197d60344bb2a3c7ca3563d691b1, bf9fe602f86a434fb7f826f3684d26e5, d37d366c98704cb9bef81eb3783b34b1, 14ea0d227abf42a0a8e8c17cfc004305, 516a49398bec48e9bd3a049e19093a45

#### Execution

Input delivery was reliable: 162 verified steps completed, with no validation or execution failures. However, many repeated directional bursts and combined diagonal keys were issued without an assessed result; long repeated Right/Up/Left sequences risked spending battery without verified progress. Directly observed productive examples include a Down move replenishing battery from 45 to 50, while multiple other moves reduced battery with no nutrient gain. Do not infer wall bumps from pixels or resource loss alone.
Evidence: 4cba692c007a43c7a324fdf0273d270c, f9b408f93e9044949722af0d49779e78, e6f7a797bb3a4dbea30bd4201b78a16e, 35148ba69d45449a86d33b970dfd5efc, gameplay_outcome_metrics

#### Strategic LLM

Recommendations captured the score formula and the need to gather nutrients, manage battery, and reach stairs, but contribution appears weak or unverified. Advice was often generic cardinal moves and reused old frames: median source-to-execution delay was 10.46 s (p95 17.41 s). Multiple moves executed from the same recommendation, including repeated Down/Right/Left, while score and nutrient measures show no clear corresponding progress; outcome attribution is unavailable. One suggestion to prioritize a nearby battery is plausible, but its successful collection is not established.
Evidence: 6b7bb2c7095348ef989eb17f59506b51, 34c0ba0a7ba84f90b58d961596cfed15, e6958955ee1f462b9f3f04414712f860, 49430db15eff46d0a0c69be8594c159e

#### OCR

OCR recognized 3,768 text regions, but none were strategically classified and none were detected as failure messages. Readable indicators show Battery 0 with Nutrients 1 during ended runs and a final active state around Battery 48, Nutrients 1, Score 1. Recognition noise and incomplete classification mean failure text cannot be reliably ruled in or out; no significant failure message is confirmed.
Evidence: gga-1:blarglike:404, gga-1:blarglike:476, gga-1:blarglike:1992, gameplay_failure_metrics

#### Memory

Strategic memory retained useful mechanics: score = floor × nutrients, movement battery cost, and the need to reach stairs. But remembered positions and resource estimates were stale or inconsistent across later requests (for example, older state described Battery 19, while later trace states differed), and advice repeated without a demonstrated update from outcomes. Retain mechanics, but refresh position/resources after each short action batch; no separate persistent-memory retention outcome is supplied.
Evidence: 6b7bb2c7095348ef989eb17f59506b51, 4526ff84332b4ddd95d5e64a69f11aff, 34c0ba0a7ba84f90b58d961596cfed15, 49430db15eff46d0a0c69be8594c159e

#### Prioritized recommendations

1. Replace long open-loop movement with short, single-direction steps and re-observe after each step or small batch; stop repeating a direction when resource/position evidence does not confirm progress. This directly targets battery waste and wandering. (evidence: input_activity, gameplay_outcome_metrics, gga-1:blarglike:604, gga-1:blarglike:1596)
2. Use an explicit route policy: collect only nearby nutrients/batteries that justify their movement cost, then path to stairs and descend; verify floor/score change before continuing exploration. The run remained on Floor 1 and score stayed at 1–2. (evidence: gga-1:blarglike:796, gga-1:blarglike:1008, gga-1:blarglike:1992)
3. Use the documented R key for restart, confirm the fresh run promptly, then resume the route; avoid multi-second restart uncertainty and repeated unverified lifecycle inputs. (evidence: start_restart_metrics, 516a49398bec48e9bd3a049e19093a45, game_context)
4. Make strategic recommendations freshness-aware: discard plans based on old screenshots/state, provide a specific target and next step, and request new perception when movement or resource changes contradict the plan. (evidence: recommendation_freshness_metrics, 34c0ba0a7ba84f90b58d961596cfed15, 49430db15eff46d0a0c69be8594c159e)
5. Classify OCR messages and track player position, floor, score, nutrients, and battery in a compact refreshed state record; current OCR classification and action-outcome coverage are insufficient to diagnose exact failures or identify consistently effective movement patterns. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, current_state_metrics)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 seconds (normalized 0.165), far short of the 600-second win. Play was dominated by repeated Core movement and digging around a narrow tunnel; Iron and Stone remained 0, and no generators, turrets, or factories were evidenced. The Core ended active at Energy 29. Some route changes occurred, but screenshots alone do not establish that any particular input caused them.
Evidence: gga-1:cavebots:1992, gga-1:cavebots:1976, gga-1:cavebots:852, gga-1:cavebots:1832, gga-1:cavebots:4

#### Recovery

No start or restart was recorded (counts 0); the trace therefore does not show a defeat/recovery cycle or test restart effectiveness. Battle timing/lifecycle is unclear: the run accumulated a 99-second score, but no PLAY-start evidence is supplied, so do not attribute score time to a confirmed battle start.
Evidence: gga-1:cavebots:1992, gga-1:cavebots:4

#### Execution

No validation or execution failures; 87 steps completed and 1 was unverified. Effective-looking patterns are limited: E coincided with Energy rising 20→21, and later dig commands were associated with positive Energy changes, but Energy also passively regenerates, so these do not prove digging/building success. Ineffective pattern: repeated clicks at fixed positions near the boundary, where OCR repeatedly reported “can't dig here” / “Unreachable block” and “Outer block (indestructible)”. Keyboard/click actions were physically confirmed, but gameplay outcomes were assessed for 0/83 eligible executions; effectiveness beyond those messages is uncertain.
Evidence: gga-1:cavebots:1992, gga-1:cavebots:96, gga-1:cavebots:480, gga-1:cavebots:1612, gga-1:cavebots:852

#### Strategic LLM

12 requests yielded 11 responses, with one unanswered; mean response latency was 7.74 s. Recommendations were generally directionally sensible about digging and gathering resources, but contribution is unverified: execution outcomes were unassessed, and spatial recommendation status was uncertain for 9/11 and stale for 2/11. Repeatedly proposing more digging at/near the indestructible boundary, without resolving the failed-dig evidence, was low-value; later advice to explore other directions was more responsive but came late. No score improvement can be attributed to recommendations.
Evidence: gga-1:cavebots:96, gga-1:cavebots:1612, gga-1:cavebots:1992, gga-1:cavebots:1788

#### OCR

OCR surfaced useful contextual instructions and blockers: “Hover over things to get contextual hints,” “RMB to move here,” “LMB to dig here,” “Unreachable block,” “Outer block (indestructible),” and “Error: can't dig here.” The classifier marked 0 strategic messages and left 1,485 recognized regions awaiting assessment; repeated OCR region counts should not be read as unique failures. The actionable failure text was nevertheless clear and recurrent.
Evidence: gga-1:cavebots:4, gga-1:cavebots:204, gga-1:cavebots:852, gga-1:cavebots:96, gga-1:cavebots:1612

#### Memory

The strategic context retained useful observations: energy regeneration, zero Iron/Stone, failed digs, and the indestructible boundary. However, it remained uncertain/inconsistent about Core location, battle phase, and whether the green area or boundary could be crossed; some recommendations continued to target the blocked edge. Memory usefulness was therefore mixed, and persistence/retention beyond this episode is unknown.
Evidence: gga-1:cavebots:188, gga-1:cavebots:336, gga-1:cavebots:992, gga-1:cavebots:1464, gga-1:cavebots:1788

#### Prioritized recommendations

1. Stop retrying blocked edge cells after “can't dig here,” “Unreachable block,” or “Outer block (indestructible)”; use the hover hint to select an explicitly diggable block adjacent to open tunnel, then verify the result before continuing. (evidence: gga-1:cavebots:96, gga-1:cavebots:480, gga-1:cavebots:852, gga-1:cavebots:1612)
2. Use a short, verified economic/defense build sequence once resources and a valid building spot are confirmed; the run ended with Iron/Stone at 0 and no evidenced generators, turrets, or factories, leaving the stated defense objective unaddressed. (evidence: gga-1:cavebots:1992, gga-1:cavebots:852, gga-1:cavebots:4)
3. Re-plan from fresh spatial evidence before each strategic action. Reduce long recommendation-to-execution delays (about 9.65 s median source-to-execution) and reject stale coordinates rather than executing a cached tunnel direction. (evidence: gga-1:cavebots:824, gga-1:cavebots:1464, gga-1:cavebots:1628)
4. Explicitly confirm PLAY opens battle and monitor defeat/OK/PLAY transitions; no start/restart was measured, so reliable battle initiation and recovery remain untested. (evidence: gga-1:cavebots:4, gga-1:cavebots:1992)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0269; raw 9) despite a highscore of 21. Gameplay repeatedly collapses to low scores, then recovers partially; the central green line and player are visible in late frames, but the run did not sustain time on-line. Across the trace, score rises in several short bursts and falls sharply after runs, consistent with repeated deaths/restarts. Action-level effectiveness is not reliably attributable: 0/107 assessed executions, and objective-change metrics report no attributable change. Direction sequences appear repetitive rather than demonstrably tuned to the current line position.
Evidence: gga-1:off_line:212, gga-1:off_line:592, gga-1:off_line:824, gga-1:off_line:1308, gga-1:off_line:1580, gga-1:off_line:1996, health-step-51, health-step-66, health-step-211, health-step-376, stop-final

#### Recovery

Start was confirmed once and relatively quick (0.82 s). Fourteen restarts were confirmed, averaging 3.75 s and growing to 6.82 s; this is a substantial recovery overhead. Space was repeatedly used at restart prompts, but score outcomes varied widely afterward, so restart effectiveness beyond successful re-entry is uncertain. The trace shows no confirmed failures in script execution; a final action was unverified.
Evidence: 1581c86b7b3f471fb6388cde4b665857, 045831d94897409ba4e3c0948d042693, 0fa2c7e6795f4e38996b1cb633d78c08, ce3ba90d01a14c94b023d48797eb1338, 184568d7515c4967a388b9af4d807cb6, 99060dad2b4e4ac08b1c97569e7baec0

#### Execution

Execution mechanics were generally reliable: 178 steps completed, with zero validation or execution failures; confirmed inputs were mostly 200 ms directional holds. The action stream cycles among single directions and diagonals, with repeated identical bursts (including five right-only actions and five down-left actions). Such repetitions are plausible causes of poor line tracking, but correlation to success/failure is unavailable. Idle intervals of 1.4 s and 3.0 s occurred; their gameplay effect is unknown. One last ArrowUp action was pending/unverified.
Evidence: cpu-keys-5bd2143e7c80, cpu-keys-967211a9c368, 3860a5b17b804be882f8bdff643e1e26, 99060dad2b4e4ac08b1c97569e7baec0

#### Strategic LLM

15 strategic requests yielded 12 responses, with no counted failures or timeouts, but no findings and no correlated recommendations/executions. Thus strategic quality and contribution to score cannot be established; the 3-request response gap is notable but not classified as failed or unanswered by the metrics.
Evidence: gga-1:off_line

#### OCR

OCR repeatedly captured the key rules: remain on the green line, avoid orange squares, collect blue squares, and score is time spent on-line; it also repeatedly read the Space restart prompt. No failure-message text or target coordinates were detected. OCR evidence mostly repeats static instructions and score values, so it does not itself validate action effects.
Evidence: gga-1:off_line:4, gga-1:off_line:104, gga-1:off_line:212, gga-1:off_line:592, gga-1:off_line:1308

#### Memory

No strategic memory entries were supplied, and no evidence shows useful gameplay lessons retained between attempts. Whether persistent memory existed outside this evidence is unknown.
Evidence: gga-1:off_line

#### Prioritized recommendations

1. Prioritize short-horizon visual line tracking: estimate player-to-green-line offset each observation, make small corrective steering inputs, and verify position before repeating a direction. Treat orange avoidance as secondary to remaining on-line, and pursue blue healing only when reachable without leaving the line. The trace supports the survival problem, but specific action causality needs validation. (evidence: gga-1:off_line:212, gga-1:off_line:824, gga-1:off_line:1996, health-step-51, health-step-66)
2. Cut restart overhead by promptly confirming the Space prompt, restarting once, then checking for active play; avoid repeated exploratory key presses while the game is at the restart screen. Track post-restart score/on-line duration to identify which recovery policy is effective. (evidence: gga-1:off_line:592, gga-1:off_line:1580, 045831d94897409ba4e3c0948d042693, ce3ba90d01a14c94b023d48797eb1338)
3. Instrument gameplay outcomes for each action: pair before/after player and line positions with score/health changes, and assess repeated action bursts. Current metrics assess none of 107 eligible executions, so effective versus ineffective controls cannot be learned confidently. (evidence: gga-1:off_line, gga-1:off_line:212, gga-1:off_line:1996)
4. Improve strategic response harvesting/correlation and retain a compact transferable policy (line-following correction, hazard avoidance, restart handling). Presently there are no findings or strategic-execution links, so strategic value and retained learning are unverified. (evidence: gga-1:off_line)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Gameplay outcome attribution is effectively missing across all four games (0 assessed actions in each), so the harness cannot tell which verified inputs advanced objectives; keep execution reliability distinct from gameplay success. [gameplay_outcome_metrics]
- OCR recognized thousands of regions but classified none strategically in any game. This leaves readable mechanics, blockers, score and resource signals underused; treat “no detected failure” as incomplete detection, not proof of no failure. [gameplay_failure_metrics]
- Strategic guidance commonly arrives too late for spatial control: source-to-execution medians were about 9.7–10.5 s for Cavebots and Blarglike, and 9.7 s for the correlated Asteroid recommendation. Advice freshness and action confirmation need gating. [recommendation_freshness_metrics]
- Script execution itself was mostly reliable, but the harness mixes completed/confirmed inputs with unverified actions and unassessed outcomes. Enforce end-to-end confirmation: intended input → physical completion → fresh state change. [script_execution, gameplay_outcome_metrics]
- Recovery consumes meaningful episode time in Blarglike and especially Off Line; the harness should verify lifecycle state promptly and avoid exploring controls at restart screens. [start_restart_metrics]

### Game-specific problems

- Asteroid Capitalist: very low normalized score (0.0347); score reached $200, collapsed to $0 near 80 s, and ended at $10. Fixed-point firing and stale positioning were not reliably tied to gains; a late restart was started but unconfirmed. [health-step-216, health-step-236, stop-final, 67778f0031304b4d91b5fb574639d57e]
- Blarglike: normalized score was 0.00111 and the run remained on Floor 1 with only one nutrient at the end. Repeated movement appears inefficient; battery depletion/recovery and restarts compounded lost time. The trace does not establish exact tile-level causes. [gga-1:blarglike:796, gga-1:blarglike:1992, start_restart_metrics]
- Cavebots: normalized score was 0.165 (99 seconds vs. 600-second win); play remained focused around a narrow tunnel, with Stone/Iron at zero and no evidenced defensive/economic structures. Repeated blocked-edge digging continued despite explicit unreachable/indestructible feedback. [gga-1:cavebots:96, gga-1:cavebots:1612, gga-1:cavebots:1992]
- Off Line: normalized score was 0.0269 (raw 9; highscore 21), with frequent collapses and 14 restarts. Directional/diagonal sequences were repetitive rather than demonstrated line tracking; action-level causality is unavailable. [gga-1:off_line:212, gga-1:off_line:1308, gga-1:off_line:1996, start_restart_metrics]

### Transferable gameplay knowledge

- Use mechanics text as policy constraints, but bind it to fresh state: aim/fire and evade in Asteroid; collect resources and reach stairs in Blarglike; dig only explicitly valid blocks and build toward defense in Cavebots; stay on the green line, avoid orange hazards, and collect blue health only when safe in Off Line. [gga-1:asteroid_capitalist:4, gga-1:blarglike:1992, gga-1:cavebots:4, gga-1:off_line:4]
- Short action batches followed by observation are a safer default than repeated open-loop inputs: they limit stale targeting, battery waste, blocked-cell repetition, and line overshoot. This is a risk-control recommendation, not proof that shorter actions alone raise score. [recommendation_freshness_metrics, input_activity]
- Preserve mechanically useful knowledge (controls, score rules, resource costs, explicit blockers); discard remembered coordinates and tactical directions unless revalidated against a current screenshot/state. [strategic_memory, recommendation_freshness_metrics]
- Confirmed physical execution is not evidence of effective gameplay. Require an objective-specific state check before promoting an action pattern as transferable. [script_execution, gameplay_outcome_metrics]

### Script consolidation decisions

- Blarglike’s 12 registered scripts are mostly duplicate cardinal moves at 150–200 ms. Consolidate to four canonical directional primitives with configurable duration; remove numbered/hash variants after migrating callers. [script_changes]
- Asteroid Capitalist proposed 37 scripts but selected actions cluster around a small set of aim/fire and movement/fire variants. Consolidate into parameterized aim/fire and move+aim/fire primitives; retain only short verified bursts and avoid fixed-coordinate aliases. [script_changes, script_execution]
- Cavebots’ 48 scripts include many near-identical clicks differing by small coordinate offsets and duration. Replace with a small set of hover/inspect, move-to-valid-cell, dig-target, and build actions whose coordinates come from fresh contextual hints; delete unvalidated coordinate variants and repeated blocked-edge plans. [script_changes, gga-1:cavebots:96]
- Off Line has no registered strategic scripts and already uses a compact set of keyboard inputs. Do not add more fixed direction macros; add only a parameterized small steering correction primitive with feedback. [script_changes, gga-1:off_line:1996]

### Prioritized recommendations

- P1 — Build objective-specific outcome attribution first: pair each completed input with fresh before/after score, resources, lifecycle, and (where relevant) player/target position; classify OCR mechanics and blockers. Without this, score tuning across all games remains guesswork. [gameplay_outcome_metrics, gameplay_failure_metrics]
- P2 — Improve the largest score opportunities with feedback policies: Off Line should continuously correct player-to-line offset; Blarglike should route from affordable nearby resources to stairs and verify floor changes; Cavebots should abandon blocked cells immediately and establish a verified resource/build progression; Asteroid should retarget after short bursts with no score gain. [gga-1:off_line:212, gga-1:blarglike:796, gga-1:cavebots:96, health-step-216]
- P3 — Add freshness-aware scheduling: reject stale spatial recommendations, obtain a new observation after each small action batch, and avoid executing queued multi-step advice after the scene changes. Strategic latency is especially mismatched to Cavebots and Blarglike movement. [recommendation_freshness_metrics]
- P4 — Make lifecycle recovery explicit and bounded: use game-specific documented restart controls, confirm menu/active state, then resume; reduce repeated restarts and verify post-restart scoring. This targets substantial overhead in Off Line and Blarglike. [start_restart_metrics, 516a49398bec48e9bd3a049e19093a45]
- P5 — Consolidate scripts as above, then benchmark canonical primitives with matched short-horizon trials and measured objective deltas; retain variants only when repeatable gains are observed. [script_changes, gameplay_outcome_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v3327-20261223_054348-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2830; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2830.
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

- Average findings length: 92.4 words across 7 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3327-20261223_054348-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 119 change(s) across Battery, Nutrients: 7 increased and 112 decreased; maximum values changed in 0 reading(s); 119 change(s) overlap verified script executions. Progress attribution: 0 passive, 113 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 3768; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3768.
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

## cavebots — v3327-20261223_054348-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1485; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1485.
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

- Average findings length: 100.0 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3327-20261223_054348-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1788; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1788.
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
| asteroid_capitalist | 6.25s | N/A | 6.25s | 1 | 1 |
| blarglike | 2.37s | 8.17s | 6.72s | 4 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.82s | 3.75s | 3.55s | 15 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 219 | 134 | 23 | 0 | 0 |
| blarglike | 336 | 180 | 497 | 0 | 0 |
| cavebots | 177 | 0 | 153 | 0 | 0 |
| off_line | 357 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/68 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/147 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/83 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/107 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 93/98 (94.9%) | 68/98 (69.4%) | 55/98 (56.1%) | 0/98 (0.0%) | 8/98 (8.2%) | 60/98 (61.2%) |
| blarglike | 159/163 (97.5%) | 147/163 (90.2%) | 89/163 (54.6%) | 0/163 (0.0%) | 136/163 (83.4%) | 150/163 (92.0%) |
| cavebots | 86/86 (100.0%) | 83/86 (96.5%) | 0/86 (0.0%) | 74/86 (86.0%) | 0/86 (0.0%) | 41/86 (47.7%) |
| off_line | 174/179 (97.2%) | 107/179 (59.8%) | 0/179 (0.0%) | 0/179 (0.0%) | 0/179 (0.0%) | 167/179 (93.3%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 68 | 0 | 0 | 0 | 0 | 0 | 0/68 |
| blarglike | 147 | 0 | 0 | 0 | 0 | 0 | 0/147 |
| cavebots | 83 | 0 | 0 | 0 | 0 | 0 | 0/83 |
| off_line | 107 | 0 | 0 | 0 | 0 | 0 | 0/107 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 1 | 7.04s / 7.04s | 2.62s / 2.62s | 9.66s / 9.66s | N/A |
| blarglike | 41 | 7.53s / 8.17s | 2.98s / 9.63s | 10.46s / 17.41s | N/A |
| cavebots | 11 | 8.95s / 9.37s | 0.55s / 1.77s | 9.65s / 10.44s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 1 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 2 | 9 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0261 | 0.0310 | 0.0310 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0033 | 0.0065 | 0.0065 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0311 | 0.0379 | 0.0379 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0012 | 0.0044 | 219 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 10 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.1305 | 0.2765 | 0.4374 | 219 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0008 | 0.0440 | 0.0440 | 12 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 219 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0020 | 0.0058 | 219 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0317 | 10.0825 | 10.0825 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.5250 | 9.2896 | 9.2896 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.5565 | 9.3185 | 9.3185 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 129.3888 | 176.8738 | 226.9776 | 419 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.7625 | 154.9076 | 226.9776 | 219 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 145.2342 | 179.6563 | 194.6663 | 200 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 9 | 9 |
| asteroid_capitalist | Delayed `4595f6ddcce04f479bcaacb6167d0c92`: 10.083s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0065, P03=0.0379, P04=0.0002, P05=0.0000, P06=0.1060, P07=0.0440, P08=3.0000, P08_processing_duration=0.0006, P09=10.0825, P10=7.8278, P11=7.8657, P12=144.3548, P12_agent_process=101.8538, P12_ppocr_worker_process=144.3548 | 1 |
| asteroid_capitalist | Delayed `3f0e4343bc174c8898bb872f1fc306a7`: 10.034s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0060, P03=0.0327, P04=0.0002, P05=0.0000, P06=0.1054, P07=0.0007, P08=2.0000, P08_processing_duration=0.0004, P09=10.0343, P10=6.2887, P11=6.3214, P12=151.5931, P12_agent_process=101.0080, P12_ppocr_worker_process=151.5931 | 1 |
| asteroid_capitalist | Delayed `f63db94aee6a4c6596ba443ec39f2f4a`: 10.034s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0047, P03=0.0315, P04=0.0002, P05=0.0000, P06=0.1056, P07=0.0017, P08=1.0000, P08_processing_duration=0.0003, P09=10.0338, P10=7.5250, P11=7.5565, P12=159.8473, P12_agent_process=101.2164, P12_ppocr_worker_process=159.8473 | 1 |
| asteroid_capitalist | Delayed `5ec1f28d02724a799882799ef08cc561`: 10.033s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0046, P03=0.0318, P04=0.0002, P06=0.1395, P07=0.0005, P08=2.0000, P08_processing_duration=0.0011, P09=10.0331, P10=7.0212, P11=7.0530, P12=176.1747, P12_agent_process=100.1286, P12_ppocr_worker_process=176.1747 | 1 |
| asteroid_capitalist | Delayed `8acb0158dfed4a47bf8976beebc05656`: 10.033s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0040, P03=0.0319, P04=0.0003, P05=0.0000, P06=0.1178, P07=0.0003, P08=1.0000, P08_processing_duration=0.0004, P09=10.0327, P10=7.7524, P11=7.7842, P12=176.3322, P12_agent_process=160.2233, P12_ppocr_worker_process=176.3322 | 1 |
| asteroid_capitalist | Delayed `21f258f998ae4a85a7e740fee9e84cc6`: 10.032s vs 10.000s | N/A | N/A | P01=0.0254, P02=0.0040, P03=0.0298, P04=0.0003, P05=0.0000, P06=0.1083, P07=0.0012, P08=4.0000, P08_processing_duration=0.0008, P09=10.0317, P10=7.7946, P11=7.8244, P12=174.1685, P12_agent_process=102.0900, P12_ppocr_worker_process=174.1685 | 1 |
| asteroid_capitalist | Delayed `a4aec53d698b424aabd8e578b8a32782`: 10.030s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0027, P03=0.0290, P04=0.0007, P05=0.0000, P06=0.1131, P07=0.0008, P08=3.0000, P08_processing_duration=0.0021, P09=10.0302, P10=9.2896, P11=9.3185, P12=140.2415, P12_agent_process=99.9638, P12_ppocr_worker_process=140.2415 | 1 |
| asteroid_capitalist | Delayed `4ede98dd1be543c9840cf3ae8eac6945`: 10.029s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0002, P03=0.0275, P04=0.0000, P06=0.1856, P07=0.0007, P08=2.0000, P08_processing_duration=0.0002, P09=10.0288, P12=136.5884, P12_agent_process=100.4719, P12_ppocr_worker_process=136.5884 | 1 |
| asteroid_capitalist | Delayed `22425fa86bc5437c9975e307205f5ac8`: 10.027s vs 10.000s | N/A | N/A | P01=0.0248, P02=0.0003, P03=0.0255, P04=0.0000, P05=0.0000, P06=0.1948, P07=0.0010, P08=2.0000, P08_processing_duration=0.0003, P09=10.0267, P10=4.6535, P11=4.6790, P12=169.0037, P12_agent_process=100.5942, P12_ppocr_worker_process=169.0037 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0321 | 0.0350 | 0.0350 | 18 |
| blarglike | Strategic prompt construction (P02) | 0.0029 | 0.0044 | 0.0044 | 18 |
| blarglike | Scheduled to inference submission (P03) | 0.0349 | 0.1181 | 0.1181 | 18 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0025 | 336 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 13 |
| blarglike | Gameplay callback duration (P06) | 0.0855 | 0.2014 | 0.3104 | 336 |
| blarglike | Event loop scheduling delay (P07) | 0.0008 | 0.1149 | 0.1149 | 18 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 5.0000 | 336 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0023 | 0.0052 | 336 |
| blarglike | Strategic request interval (P09) | 10.0360 | 10.1524 | 10.1524 | 17 |
| blarglike | Strategic inference duration (P10) | 7.1280 | 7.6611 | 7.6611 | 17 |
| blarglike | Total strategic request duration (P11) | 7.1628 | 7.6961 | 7.6961 | 17 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 134.5098 | 185.7388 | 209.5537 | 654 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 102.3464 | 156.7004 | 205.7713 | 336 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 159.7544 | 188.5520 | 209.5537 | 318 |
| blarglike | Delayed strategic requests | N/A | N/A | 11 | 11 |
| blarglike | Delayed `9ff452c1777b4ad8b2d517003d20b52b`: 10.152s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0036, P03=0.0366, P04=0.0003, P05=0.0001, P06=0.1310, P07=0.1149, P08=3.0000, P08_processing_duration=0.0011, P09=10.1524, P10=7.2961, P11=7.3327, P12=181.2238, P12_agent_process=101.1798, P12_ppocr_worker_process=181.2238 | 1 |
| blarglike | Delayed `e6958955ee1f462b9f3f04414712f860`: 10.127s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0038, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.1157, P07=0.0911, P08=2.0000, P08_processing_duration=0.0002, P09=10.1265, P10=7.6611, P11=7.6961, P12=146.8729, P12_agent_process=105.9785, P12_ppocr_worker_process=146.8729 | 1 |
| blarglike | Delayed `c0866687f65e40139e67c8d6599faffc`: 10.120s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0034, P03=0.1181, P04=0.0006, P05=0.0000, P06=0.1083, P07=0.0014, P08=2.0000, P08_processing_duration=0.0006, P09=10.1202, P10=7.1587, P11=7.2768, P12=161.7594, P12_agent_process=101.4954, P12_ppocr_worker_process=161.7594 | 1 |
| blarglike | Delayed `00c420fdec464cd39ba75877f17c490e`: 10.117s vs 10.000s | N/A | N/A | P01=0.0341, P02=0.0042, P03=0.1141, P04=0.0004, P05=0.0000, P06=0.0816, P07=0.0009, P08=2.0000, P08_processing_duration=0.0002, P09=10.1167, P10=7.4228, P11=7.5369, P12=171.5257, P12_agent_process=102.4150, P12_ppocr_worker_process=171.5257 | 1 |
| blarglike | Delayed `f5ce46e78b1d4e4d8888c5949c3560c3`: 10.094s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0032, P03=0.0356, P04=0.0005, P05=0.0000, P06=0.0797, P07=0.0574, P08=2.0000, P08_processing_duration=0.0002, P09=10.0943, P10=6.9822, P11=7.0178, P12=164.9241, P12_agent_process=102.0126, P12_ppocr_worker_process=164.9241 | 1 |
| blarglike | Delayed `34c0ba0a7ba84f90b58d961596cfed15`: 10.073s vs 10.000s | N/A | N/A | P01=0.0350, P02=0.0029, P03=0.0385, P04=0.0005, P05=0.0000, P06=0.0822, P07=0.0344, P08=2.0000, P08_processing_duration=0.0002, P09=10.0733, P10=7.1752, P11=7.2136, P12=193.8966, P12_agent_process=130.7058, P12_ppocr_worker_process=193.8966 | 1 |
| blarglike | Delayed `d712f59b21ae4205b8e53f29dad5dd1f`: 10.039s vs 10.000s | N/A | N/A | P01=0.0341, P02=0.0029, P03=0.0373, P04=0.0004, P06=0.0360, P07=0.0005, P08=2.0000, P08_processing_duration=0.0005, P09=10.0390, P10=5.5264, P11=5.5637, P12=175.8628, P12_agent_process=104.8017, P12_ppocr_worker_process=175.8628 | 1 |
| blarglike | Delayed `49430db15eff46d0a0c69be8594c159e`: 10.036s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0032, P03=0.0339, P04=0.0005, P05=0.0000, P06=0.1139, P07=0.0008, P08=1.0000, P08_processing_duration=0.0011, P09=10.0361, P10=7.2426, P11=7.2765, P12=186.6285, P12_agent_process=148.7086, P12_ppocr_worker_process=186.6285 | 1 |
| blarglike | Delayed `bf65b526dc7c4c13aa2e913dbece5e92`: 10.036s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0043, P03=0.0349, P04=0.0004, P06=0.0868, P07=0.0002, P08=2.0000, P08_processing_duration=0.0019, P09=10.0360, P10=7.1280, P11=7.1628, P12=160.9077, P12_agent_process=102.7355, P12_ppocr_worker_process=160.9077 | 1 |
| blarglike | Delayed `d77415038e7747d7938db6ae681cc3a3`: 10.036s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0028, P03=0.0344, P04=0.0003, P05=0.0000, P06=0.0411, P07=0.0008, P08=2.0000, P08_processing_duration=0.0001, P09=10.0359, P10=7.4617, P11=7.4961, P12=158.7997, P12_agent_process=104.1190, P12_ppocr_worker_process=158.7997 | 1 |
| blarglike | Delayed `6b7bb2c7095348ef989eb17f59506b51`: 10.001s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0023, P03=0.0329, P04=0.0003, P05=0.0000, P06=0.0343, P07=0.0011, P08=2.0000, P08_processing_duration=0.0002, P09=10.0006, P10=7.0714, P11=7.1043, P12=174.4957, P12_agent_process=104.3290, P12_ppocr_worker_process=174.4957 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0298 | 0.0352 | 0.0352 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0050 | 0.0069 | 0.0069 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0353 | 0.5167 | 0.5167 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0006 | 0.0024 | 0.0049 | 177 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1905 | 0.8190 | 0.8942 | 177 |
| cavebots | Event loop scheduling delay (P07) | 0.0901 | 0.5039 | 0.5039 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 177 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0025 | 0.0092 | 177 |
| cavebots | Strategic request interval (P09) | 10.1463 | 10.5387 | 10.5387 | 11 |
| cavebots | Strategic inference duration (P10) | 7.8618 | 9.2494 | 9.2494 | 11 |
| cavebots | Total strategic request duration (P11) | 7.9383 | 9.2795 | 9.2795 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 141.6441 | 185.5982 | 316.2162 | 332 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.4777 | 193.5905 | 212.6548 | 177 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 151.9703 | 175.9042 | 316.2162 | 155 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `3607c3aecf9b43a1819dcf3c1d2f6cb4`: 10.539s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0058, P03=0.0344, P04=0.0003, P05=0.0000, P06=0.5050, P07=0.5039, P08=3.0000, P08_processing_duration=0.0004, P09=10.5387, P10=7.6961, P11=7.7305, P12=316.2162, P12_agent_process=103.0660, P12_ppocr_worker_process=316.2162 | 1 |
| cavebots | Delayed `1e31a0c421304e7998f1d98fd49a1113`: 10.518s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0054, P03=0.5167, P04=0.0007, P05=0.0000, P06=0.4874, P07=0.0009, P08=2.0000, P08_processing_duration=0.0011, P09=10.5185, P10=7.4217, P11=7.9383, P12=146.6433, P12_agent_process=103.5029, P12_ppocr_worker_process=146.6433 | 1 |
| cavebots | Delayed `dd66d7e497744cf2a3992320ad7ff61c`: 10.418s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0057, P03=0.0358, P04=0.0003, P05=0.0000, P06=0.4745, P07=0.3820, P08=2.0000, P08_processing_duration=0.0010, P09=10.4184, P10=6.8510, P11=6.8868, P12=140.1060, P12_agent_process=183.8019, P12_ppocr_worker_process=140.1060 | 1 |
| cavebots | Delayed `a51a0a7740fd4acdb7d2f9532d1eb077`: 10.313s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0042, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.5030, P07=0.2769, P08=2.0000, P08_processing_duration=0.0008, P09=10.3128, P10=7.4626, P11=7.4977, P12=157.8055, P12_agent_process=103.9178, P12_ppocr_worker_process=157.8055 | 1 |
| cavebots | Delayed `660f02189d29497f9958f823907ff952`: 10.157s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0053, P03=0.0364, P04=0.0003, P05=0.0000, P06=0.4825, P07=0.1184, P08=1.0000, P08_processing_duration=0.0005, P09=10.1567, P10=7.5639, P11=7.6003, P12=172.1985, P12_agent_process=103.1254, P12_ppocr_worker_process=172.1985 | 1 |
| cavebots | Delayed `5adadcaeff0046b4a46eaedc6a06ab68`: 10.146s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0042, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.5225, P07=0.1103, P08=1.0000, P08_processing_duration=0.0004, P09=10.1463, P10=8.0568, P11=8.0923, P12=185.5982, P12_agent_process=157.4387, P12_ppocr_worker_process=185.5982 | 1 |
| cavebots | Delayed `3c199c414adb450fb9e5af7c1f4b9fd6`: 10.138s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0035, P03=0.0328, P04=0.0002, P05=0.0000, P06=0.4938, P07=0.1044, P08=2.0000, P08_processing_duration=0.0004, P09=10.1378, P10=7.8618, P11=7.8946, P12=159.7163, P12_agent_process=118.2442, P12_ppocr_worker_process=159.7163 | 1 |
| cavebots | Delayed `ecafd45d93f8460c9adb8c8e19280093`: 10.117s vs 10.000s | N/A | N/A | P01=0.0352, P02=0.0048, P03=0.0408, P04=0.0013, P05=0.0000, P06=0.5153, P07=0.0757, P08=3.0000, P08_processing_duration=0.0008, P09=10.1172, P10=7.9935, P11=8.0342, P12=169.7413, P12_agent_process=103.5370, P12_ppocr_worker_process=169.7413 | 1 |
| cavebots | Delayed `ddc66031207840ccbdb070e08c2a816c`: 10.036s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0053, P03=0.0344, P04=0.0006, P06=0.5034, P07=0.0007, P08=1.0000, P08_processing_duration=0.0009, P09=10.0357, P12=172.8852, P12_agent_process=102.9759, P12_ppocr_worker_process=172.8852 | 1 |
| cavebots | Delayed `09494487ac68422f8226ca8c0ce6e712`: 10.033s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0035, P03=0.0301, P04=0.0003, P05=0.0000, P06=0.5114, P07=0.0020, P08=3.0000, P08_processing_duration=0.0016, P09=10.0326, P10=9.2494, P11=9.2795, P12=172.0705, P12_agent_process=102.5379, P12_ppocr_worker_process=172.0705 | 1 |
| cavebots | Delayed `a164caba17f84d1d9d738f0241dd42d1`: 10.030s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0033, P03=0.0287, P04=0.0003, P05=0.0000, P06=0.4855, P07=0.0011, P08=2.0000, P08_processing_duration=0.0008, P09=10.0303, P10=8.0455, P11=8.0742, P12=168.0812, P12_agent_process=103.6145, P12_ppocr_worker_process=168.0812 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0007 | 0.0007 | 15 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0004 | 0.0004 | 15 |
| off_line | Scheduled to inference submission (P03) | 0.0011 | 0.0014 | 0.0014 | 15 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0001 | 0.0003 | 357 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 12 |
| off_line | Gameplay callback duration (P06) | 0.0912 | 0.1905 | 0.2335 | 357 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0000 | 0.0000 | 15 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 357 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0007 | 0.0072 | 357 |
| off_line | Strategic request interval (P09) | 6.6246 | 9.8297 | 9.8297 | 14 |
| off_line | Strategic inference duration (P10) | 2.0837 | 2.2135 | 2.2135 | 15 |
| off_line | Total strategic request duration (P11) | 2.0844 | 2.2146 | 2.2146 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 121.8884 | 221.8075 | 290.6041 | 696 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.0471 | 132.5663 | 163.3839 | 357 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 168.8430 | 238.3287 | 290.6041 | 339 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2830 | 0 | 2830 | 0 |
| blarglike | 3768 | 0 | 3768 | 0 |
| cavebots | 1485 | 0 | 1485 | 0 |
| off_line | 1788 | 0 | 1788 | 0 |
