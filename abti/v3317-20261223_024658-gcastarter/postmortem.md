# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Final score was $490 (normalized 0.0851). Score rose from $0 to $490, then stalled at 77.2s through the 100s endpoint. The trace has no assessed action outcomes and objective-indicator attribution is empty, so individual kill/action causality is not established. Eight proposed scripts failed validation; 19 eligible executions were unassessed. [gga-1:asteroid_capitalist:1992] [health-step-251] [health-step-326] [0c62d3c27a374886aa051153d24966f7] [9ca92de14de74dbd9a7c9c7140366ba2]
Evidence: gga-1:asteroid_capitalist:1992, health-step-251, health-step-326, 0c62d3c27a374886aa051153d24966f7, 9ca92de14de74dbd9a7c9c7140366ba2

#### Recovery

One start was confirmed, averaging 7.26s. No restart opportunity was recorded. The final screen shows a Play button after the $490 result, but no restart was attempted; restart effectiveness is therefore unknown. [b9fc23200abf4457a411fdda57df8d6d] [gga-1:asteroid_capitalist:1992]
Evidence: b9fc23200abf4457a411fdda57df8d6d, gga-1:asteroid_capitalist:1992

#### Execution

Confirmed firing plus movement/aiming was the principal action pattern. Score increased during the broader run, including $210→$410 during the interval containing the 1.5s fly-up/fire action; this is correlated, not proof that action caused the gain. Long stationary fire/aim and rightward fire were followed by extended flat score periods; effectiveness of individual executions remains unverified. Several requested 2–3s actions actually lasted substantially less, including the final pending action; this limits interpretation. [health-step-121] [health-step-206] [health-step-216] [health-step-251] [health-step-326] [9ca92de14de74dbd9a7c9c7140366ba2] [a47e09fbeb9444e4bf8d6c3069d39a52] [fa0219c18685420f8ca5b40b96b4fd5a]
Evidence: health-step-121, health-step-206, health-step-216, health-step-251, health-step-326, 9ca92de14de74dbd9a7c9c7140366ba2, a47e09fbeb9444e4bf8d6c3069d39a52, fa0219c18685420f8ca5b40b96b4fd5a

#### Strategic LLM

All 11 strategic requests returned valid responses with no reported failures, but mean latency was 6.58s (p95 9.04s). Spatial recommendations were stale for 7 of 9 correlated executions, with median source-to-execution delay 17.07s; several repeated fixed-aim plans continued despite score stagnation. Strategic contribution is mixed/uncertain: action-associated score deltas appear in execution records, but outcome assessment is empty and attribution is not reliable. [8618f5813fe24b6c8d372f0e834708cc] [4ca2e80cd9934d1cb9e8a79dd96af71a] [4151dbe2377043f787f1ade7c3dda1d0] [3462f3f9accc421c8d5d6db95b7b3d5f] [7f53a91edb7341dfabff2907760dc580]
Evidence: 8618f5813fe24b6c8d372f0e834708cc, 4ca2e80cd9934d1cb9e8a79dd96af71a, 4151dbe2377043f787f1ade7c3dda1d0, 3462f3f9accc421c8d5d6db95b7b3d5f, 7f53a91edb7341dfabff2907760dc580

#### OCR

OCR captured instructions to move with WASD/arrows and aim/shoot with the mouse; the opening screen also explains the bounty objective. At the end it recognized “CONGRATULATIONS, YOU EARNED” and “$490.” No failure messages were detected; 2,229 recognized regions await strategic classification, many of them noisy glyphs, so absence of failure text is not conclusive beyond the detector count. [gga-1:asteroid_capitalist:4] [gga-1:asteroid_capitalist:124] [gga-1:asteroid_capitalist:1780] [gga-1:asteroid_capitalist:1896]
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:124, gga-1:asteroid_capitalist:1780, gga-1:asteroid_capitalist:1896

#### Memory

Useful retained strategic memory included controls, score-as-kill-bounty objective, and the early hypothesis that firing below the player might miss enemies; later notes recommended aiming at visible enemy clusters. However, findings became inconsistent (score/lives/player position errors and contradictory claims) and repeated older spatial targets were reused after long delays. No persistent post-run memory retention is established by this evidence. [8618f5813fe24b6c8d372f0e834708cc] [4ca2e80cd9934d1cb9e8a79dd96af71a] [4151dbe2377043f787f1ade7c3dda1d0] [7f53a91edb7341df8a7c9c7140366ba2]
Evidence: 8618f5813fe24b6c8d372f0e834708cc, 4ca2e80cd9934d1cb9e8a79dd96af71a, 4151dbe2377043f787f1ade7c3dda1d0, 7f53a91edb7341df8a7c9c7140366ba2

#### Prioritized recommendations

1. After score plateaus, stop repeating fixed-direction/fixed-aim actions; reobserve and select a fresh visible enemy target, then use short fire-and-move bursts and verify score change before continuing. (evidence: health-step-251, health-step-326, gga-1:asteroid_capitalist:1484, gga-1:asteroid_capitalist:1672)
2. Reduce strategic loop latency and recommendation age: use current-frame spatial targets and shorten the observe→recommend→execute cycle; 7/9 spatial executions were stale and median source-to-execution delay was 17.07s. (evidence: 8618f5813fe24b6c8d372f0e834708cc, 3462f3f9accc421c8d5d6db95b7b3d5f, 7f53a91edb7341df8a7c9c7140366ba7)
3. Repair script validation failures before gameplay; eight movement/fire script IDs were rejected, reducing the available action repertoire. Preserve validated basic controls and test each new script before relying on it. (evidence: aim_and_fire, aim_fire_hold, fly_and_shoot, script_execution)
4. Track health/lives and score with reliable targeted OCR or visual checks, and classify failure/instruction text instead of leaving all 2,229 OCR regions awaiting assessment. (evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:124, gga-1:asteroid_capitalist:1992)

### blarglike

**Status:** complete

#### Gameplay

Poor result: normalized score 0.00333 (raw 1), ending Floor 1 with 1 nutrient and Battery 4/50. Score briefly reached 4 on Floor 2, then fell to 1; the trace shows repeated exploration and long one-direction runs while score/resources stagnated. Outcome labels are unavailable (0/95 assessed), so individual effective/ineffective classifications remain uncertain. Strongly supported useful pattern: collecting battery pickups replenished energy (e.g., +7 and +19). Wasteful pattern: repeated moves without nutrient/score gain while battery declined; do not infer wall bumps from pixels alone.
Evidence: score_progression, current_state_metrics, gameplay_outcome_metrics, objective_indicator_metrics, executions, representative_ocr_messages

#### Recovery

One start and one restart both confirmed. Start took 2.64s; restart averaged 9.57s, so restart was notably slower. The run did restart, but the restarted trajectory again ended with only 1 score; whether the restart itself caused the later low score is unknown.
Evidence: start_restart_metrics, executions, score_progression

#### Execution

Physical input delivery was generally reliable (103 completed verified steps; one pending step; no mismatch/failure), but four exploratory scripts were rejected at validation. Several repeated same-direction sequences lasted 7–17s and should have been interrupted for state re-checking. Multi-key diagonal inputs were used despite the stated one-grid-step arrow controls, so their movement semantics are uncertain. A 200ms idle had no battery change; ordinary moves typically cost battery, while some pickup-correlated actions replenished it.
Evidence: script_execution, input_activity, executions, game_context, objective_indicator_metrics

#### Strategic LLM

Recommendations had useful high-level mechanics (score = floor × nutrients; moves consume battery; collect resources and descend), but contributed weakly in practice. Strategic calls were slow (mean 7.07s, p95 8.40s); most executed actions followed generic four-direction lists, often 36s after response and 40s after source observation. Advice repeated stale or contradictory floor/resource estimates and did not reliably yield a route to stairs or sustained score. One unanswered request; other calls had no counted failure/timeout.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory, executions, score_progression

#### OCR

OCR captured key HUD values and restart text, including Battery 0/50 and the restart prompt, but also produced many garbled fragments. No failure messages were classified: 0 detected failure messages and 0 strategically classified messages despite 2,597 recognized text regions. Thus the trace supports an observed battery-exhaustion/restart prompt, not a confidently parsed failure explanation.
Evidence: gameplay_failure_metrics, representative_ocr_messages, current_state_metrics

#### Memory

Useful retained facts included the score formula, per-move battery cost, collectible objectives, and some spatial estimates. Retention quality was mixed: later findings contradicted actual state (e.g., Floor 1/score 1 after a Floor 2/score 4 phase), and resource/object labels/locations were sometimes uncertain. Treat map annotations and carried-forward position as unverified; refresh from current observations and verify actions before reusing memory.
Evidence: strategic_memory, representative_ocr_messages, score_progression, current_state_metrics

#### Prioritized recommendations

1. Replace blind repeated-direction exploration with short single-step moves, re-observe after each, and stop/replan when battery falls without verified pickup, nutrient, or floor progress. Track HUD state and avoid sending input during animation. (evidence: game_context, input_activity, objective_indicator_metrics, score_progression)
2. Plan an explicit route that gathers reachable nutrients and battery pickups, then reaches stairs; verify pickups and floor transitions from HUD changes. Distinguish battery pickups from nutrient flowers rather than relying on uncertain visual labels. (evidence: game_context, executions, representative_ocr_messages, score_progression)
3. Make strategic recommendations state-grounded and timely: refresh screenshot/state before each route decision, correct contradictory floor/resource memory, and avoid replaying generic direction menus. Reduce the 7s call latency and 36s response-to-execution delay where feasible. (evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory)
4. Improve OCR/assessment of HUD and terminal text, and label outcomes using correlated score/resource traces; current 0% outcome assessment prevents reliable attribution of useful versus wasteful actions. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, current_state_metrics)
5. Keep start handling as confirmed; optimize restart recognition/trigger latency (9.57s average) and immediately validate the new run state after pressing R. (evidence: start_restart_metrics, executions)

### cavebots

**Status:** complete

#### Gameplay

Very poor objective progress: score is 99 s (0.165 normalized) of the 600 s maximum, with no battle start recorded. Gameplay mostly repeated digging into unreachable or indestructible blocks; by the end Iron remains 0 and Stone is only 1. One generator build was attempted, but construction is not confirmed. The trace does not support a claim that any dig pattern improved survival.
Evidence: benchmark_score, script_execution, current_state_metrics, objective_indicator_metrics, gga-1:cavebots:4, gga-1:cavebots:320, gga-1:cavebots:1980

#### Recovery

No PLAY start or battle restart is recorded (start/restart counts and confirmations are zero). Repeated clicks at fixed coordinates, including early clicks at the presumed PLAY location, did not produce a confirmed start. It is uncertain whether the clicks missed PLAY or the start transition was otherwise unrecognized. No defeat/restart cycle is evidenced.
Evidence: start_restart_metrics, script_execution, gga-1:cavebots:4

#### Execution

Physical inputs were generally completed, but script validation rejected 9 scripts and no execution failures were counted. Most useful observed pattern was a single ArrowDown camera scroll; it changed the view, not necessarily game progress. Digging repeatedly at fixed or closely spaced coordinates was ineffective: OCR repeatedly reported “Unreachable block” / “Error: can't dig here,” while resources stayed nearly unchanged. No trace-backed effective defense or survival action is established. Late strategic actions also relied on stale spatial context: 46 of 49 correlated executions were stale; the last dig was pending/unconfirmed.
Evidence: script_execution, input_activity, gameplay_failure_metrics, current_state_metrics, recommendation_freshness_metrics, 44d70ae79bd84828b346debaf7f16e77, d09d774bcaaf45f7b676e2f991fc71a4

#### Strategic LLM

12 requests yielded 11 responses and one unanswered request; latency averaged 7.8 s. Recommendations identified key mechanics (adjacency, unreachable blocks, build controls) and occasionally proposed generator construction, but contribution was weak: repeated dig scripts persisted despite failure messages, recommendations were often spatially stale by execution, and no sustained build/defense plan or survival benefit is demonstrated. Exact causal contribution is uncertain because action outcomes were not systematically assessed.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory, script_changes

#### OCR

OCR reliably surfaced important contextual guidance and failures: “Hover over things to get contextual hints,” “Outer block (indestructible),” “Unreachable block,” “Error: can't dig here,” and a “Forest area / RMB to move here” hint. Yet all 1,404 recognized messages await strategic classification, so failure-message handling was not operationally closed-loop. OCR shows Energy increasing passively from 20 to 27; this should not be mistaken for evidence that digging/building caused the gain.
Evidence: gameplay_failure_metrics, objective_indicator_metrics, gga-1:cavebots:96, gga-1:cavebots:320, gga-1:cavebots:496, gga-1:cavebots:1980

#### Memory

Useful retained facts included the left-click adjacency rule, the indestructible outer wall, Q for generator, and right-click movement hint. However, later memory/findings contradicted earlier location estimates and repeated the same unreachable-block diagnosis without converting it into a verified action change. Memory retention is evident; effective use is not.
Evidence: strategic_memory, gga-1:cavebots:320, gga-1:cavebots:496, gga-1:cavebots:512, gga-1:cavebots:1980

#### Prioritized recommendations

1. Make starting the battle the first verified objective: click PLAY once, inspect the resulting screen/state, and retry only when evidence shows the battle did not open. Do not spend the opening on repeated clicks at an assumed coordinate. (evidence: start_restart_metrics, script_execution, benchmark_score)
2. Use a failure-gated dig loop: target one visibly adjacent, reachable block, then reassess fresh visual/OCR state; stop or change target immediately on “Unreachable block,” “can't dig here,” or “indestructible.” Avoid replaying long coordinate sequences from stale frames. (evidence: gameplay_failure_metrics, recommendation_freshness_metrics, gga-1:cavebots:320, gga-1:cavebots:1980)
3. Prioritize building a working economy/defense after confirming resources and a legal placement spot: hover for contextual build hints, select the spot, press Q/W/E/R as indicated, and verify the structure before moving on. Do not assume the attempted generator built successfully. (evidence: script_execution, strategic_memory, gga-1:cavebots:512, current_state_metrics)
4. Close the strategic feedback loop: classify OCR messages, harvest responses promptly, and score action outcomes using before/after state and screenshots. This should prevent repeated ineffective scripts and distinguish passive Energy regeneration from action-caused progress. (evidence: gameplay_failure_metrics, strategic_llm, gameplay_outcome_metrics, objective_indicator_metrics)

### off_line

**Status:** complete

#### Gameplay

Very low score (raw 7; normalized 0.0294). Gameplay repeatedly ends after short bouts: score rises to 21 by 10.2s, then falls to 2 by 13.4s; reaches 23 at 44.6s, then falls to 3 at 48.4s. The game instructions identify the core objective as staying on the green line, avoiding orange squares, and collecting blue healing squares. Screenshots show the player frequently off the line and orange hazards near the player, but causality for individual deaths is not established. 15 restarts and repeated score resets indicate poor survival.
Evidence: gga-1:off_line:4, health-step-51, health-step-66, health-step-201, health-step-216, gga-1:off_line:212, gga-1:off_line:896, gga-1:off_line:748, gga-1:off_line:1824, stop-final

#### Recovery

One start and 15 restart opportunities; 16 of 17 were confirmed. Start averaged 0.80s, while confirmed restarts averaged 3.30s, with one lasting 8.44s. The final restart at 96.6s remained unconfirmed. Recovery is frequent and sometimes slow, consuming play time; use the explicit Space prompt and verify the game has restarted before resuming steering. 0.31s fastest recovery shows quicker recovery is possible.
Evidence: 07c86aa76a4f4a01be8ae3e2d9978f3a, 5b57fe96f9d44412bf245a5b99c944cd, 3eb459f7ca7d41ffbc1343508eba8299, ecc3c399f6af4e58bea05c4afe8fd10, start-space-165039e8bac4, restart-space-5b27ad65936b

#### Execution

No script validation or execution failures; 177 completed and one unverified step. Inputs were physically confirmed for most executions. Repeated fixed-direction chunks (e.g. ArrowDown+ArrowLeft, ArrowDown+ArrowRight, ArrowRight) sometimes coincided with score gains and sometimes with later score resets. This trace does not establish which individual input was effective or harmful; long blind repetition and idle intervals are weak patterns given the need to track a narrow moving line and hazards.
Evidence: script_execution, input_activity, health-step-51, health-step-66, health-step-201, health-step-216, health-step-346

#### Strategic LLM

18 strategic requests, 12 responses, no recorded errors, but no strategic findings and zero correlated recommendation-to-execution records. Thus contribution and recommendation quality cannot be established; no evidence shows strategic guidance informed gameplay.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

OCR repeatedly captured useful instructions: stay on green line, avoid orange squares, collect blue squares, and score is time on the line. The text was generally readable, though OCR also emitted noisy fragments. It recorded no detected/classified failure messages; therefore no specific failure message is available to explain deaths. The recurring title-screen prompt 'press space to start' is significant, and screenshots confirm frequent title-screen states.
Evidence: gga-1:off_line:4, gga-1:off_line:1992, gameplay_failure_metrics, gga-1:off_line:1656, gga-1:off_line:1824

#### Memory

No strategic memory entries are supplied, so useful or retained memory cannot be assessed. The game instructions themselves provide useful tactical knowledge, but there is no evidence it was encoded or retained across restarts.
Evidence: strategic_memory, gga-1:off_line:4

#### Prioritized recommendations

1. Replace repeated open-loop directional chunks with short, visually checked steering corrections that prioritize staying on the green line and avoiding orange hazards; only divert for blue healing squares when the route remains safe. Validate actions against score/survival outcomes rather than inferring success from pixel changes. (evidence: gga-1:off_line:212, gga-1:off_line:896, gga-1:off_line:1824, health-step-201, health-step-216, gameplay_outcome_metrics)
2. Make restart handling prompt-driven: after a death/title state, press Space once, confirm active gameplay, then steer. Reduce restart delay and avoid spending multiple seconds in uncertain state; improve verification of the final unconfirmed restart. (evidence: start_restart_metrics, 5b57fe96f9d44412bf245a5b99c944cd, ecc3c399f6af4e58bea05c4afe8fd10, gga-1:off_line:1656, gga-1:off_line:1992)
3. Improve outcome instrumentation and strategic linkage: assess executed chunks with before/after score and health, and attach each strategic recommendation to its execution. Current outcome assessment is 0/101 and no recommendations are correlated, so effective versus ineffective patterns remain uncertain. (evidence: gameplay_outcome_metrics, recommendation_freshness_metrics, strategic_llm)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Evidence IDs here identify supplied trace observations, metric groups, and execution/request IDs; no separate harness evidence IDs were supplied.
- Outcome attribution is broadly under-instrumented: the assessments report zero assessed outcomes for Blarglike and Off Line, no score-change coverage for CaveBots, and no reliable action-level attribution for Asteroid Capitalist. Pixel or score changes alone should not be treated as proof of causality.
- OCR text is collected but not operationally closed-loop: thousands of regions remain awaiting strategic classification in Asteroid Capitalist, Blarglike, and CaveBots. This leaves instructions, resource state, and failure cues unused or unverified.
- Strategic advice often arrives too late for spatial decisions: correlated recommendations were mostly stale in Asteroid Capitalist and CaveBots, and Blarglike actions had long response-to-execution delays. Off Line had no recommendation-to-execution linkage.
- The script catalog is noisy: repeated near-duplicate variants, validation rejections, and multiple durations/coordinates complicate selection. Physical input delivery was generally reliable, so the main issue is action validity and feedback rather than basic input transport.

### Game-specific problems

- Asteroid Capitalist: score reached $490 / 0.0851 normalized but flatlined after 77.2s; spatial recommendations were stale in 7/9 correlated executions and 8 script IDs failed validation. Action effectiveness is unverified; the final action was pending.
- Blarglike: ended at raw score 1 / 0.00333 normalized, Floor 1, Battery 4/50, Nutrients 1. A restart was confirmed but did not yield sustained progress; repeated long directional sequences consumed resources without verified score/floor gains. Battery pickups were associated with replenishment, not proof of a general route.
- CaveBots: score 99 / 600 seconds (0.165 normalized) with no battle start recorded; repeated unreachable/invalid digging, no confirmed generator construction, and 46/49 correlated recommendation executions stale. It is uncertain whether start clicks missed PLAY or the transition was simply unrecognized.
- Off Line: raw score 7 / 0.0294 normalized despite 15 restarts; score repeatedly reset after brief peaks. The stated line/hazard objective was not translated into sustained survival. Restart recovery averaged 3.30s, with one final restart unconfirmed.

### Transferable gameplay knowledge

- Use short, state-checked actions in changing or spatial environments; reobserve before acting on old target coordinates. This is especially important where recommendation freshness was poor (Asteroid Capitalist, CaveBots).
- Treat explicit game instructions and HUD/resource deltas as the strongest available planning signals: stay on Off Line’s green line, avoid orange hazards, collect blue healing; in Blarglike, movement costs battery and pickups can replenish it; in CaveBots, check adjacency/reachability and contextual build hints.
- Use a stop-and-replan rule when the objective metric stalls or a failure cue repeats. Repeating a validated input is not evidence that it remains useful, and visual change alone does not establish progress.
- Verify phase transitions before committing to a plan: confirm CaveBots battle start, confirm Off Line restart via Space, and verify any attempted build or pickup through state/resource evidence.

### Script consolidation decisions

- Asteroid Capitalist: consolidate the many aim/fire and movement/fire variants into a small validated set of short fire-and-move primitives plus a neutral/aim action. Retain only after validation; avoid long fixed-aim holds and stale-coordinate variants.
- Blarglike: collapse explore/move directional duplicates and duration variants into four single-step arrow actions with explicit reobserve-and-verify behavior. Remove separate explore aliases unless they encode a distinct validated action.
- CaveBots: replace the expanding coordinate-specific dig script family with a small parameterized adjacent-target action, plus verified start, camera-scroll, and build primitives. Reject long or stale coordinate sequences and gate repeated digs on fresh reachability feedback.
- Off Line: retain the already reliable arrow-key primitives; do not add another open-loop macro family. Consolidate restart handling around a Space action followed by explicit active-state confirmation.

### Prioritized recommendations

- 1. Add a closed-loop action gate across games: after each short action, read score/resources/phase and classify OCR cues; stop or change action on plateau, resource drain, invalid-target text, or restart/title state. This addresses the largest cross-game failure mode without assuming causality from pixels.
- 2. Prioritize game-specific objective progress: in CaveBots verify PLAY first, then use reachable adjacent blocks and confirm a legal generator/defense build; in Off Line steer to remain on the green line and avoid orange hazards; in Blarglike preserve battery while seeking verified nutrients/stairs; in Asteroid Capitalist abandon fixed aim after stagnation and reacquire visible targets.
- 3. Shorten the observe→recommend→execute loop and invalidate stale spatial plans. Prefer current-frame decisions over queued multi-action plans; schedule a fresh observation before later steps in any sequence.
- 4. Simplify and validate scripts before use. Resolve the reported rejected scripts and deduplicate variants, while retaining the generally reliable physical-input path. For CaveBots and Asteroid Capitalist, test each new primitive before broad deployment.
- 5. Make recovery prompt- and state-driven: confirm each start/restart transition, then resume gameplay only after active state is observed; prioritize Off Line’s repeated restarts and CaveBots’ unconfirmed start, while avoiding unnecessary restarts in other games.
- 6. Improve outcome instrumentation and score-facing evaluation: record per-action before/after objective and resource state, classify OCR failure/instruction messages, and correlate recommendations to executions. Use benchmark score progression—not raw pixel changes—to validate whether changes improve score.

## Deterministic evidence and metrics

## asteroid_capitalist — v3317-20261223_024658-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2229; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2229.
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

- Average findings length: 84.9 words across 10 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3317-20261223_024658-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 85 change(s) across BatterY, Battery: 6 increased and 78 decreased; maximum values changed in 1 reading(s); 85 change(s) overlap verified script executions. Progress attribution: 1 passive, 82 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 88.0 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3317-20261223_024658-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 9 increased and 1 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 1 passive, 3 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 96.5 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3317-20261223_024658-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1909; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1909.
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
| blarglike | 2.64s | 9.57s | 6.11s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 3.30s | 3.15s | 16 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 176 | 133 | 0 | 0 | 0 |
| blarglike | 210 | 140 | 322 | 0 | 0 |
| cavebots | 177 | 0 | 288 | 0 | 0 |
| off_line | 355 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/19 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/95 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/73 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/101 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 29/30 (96.7%) | 19/30 (63.3%) | 10/30 (33.3%) | 0/30 (0.0%) | 0/30 (0.0%) | 19/30 (63.3%) |
| blarglike | 102/104 (98.1%) | 95/104 (91.3%) | 69/104 (66.3%) | 0/104 (0.0%) | 90/104 (86.5%) | 37/104 (35.6%) |
| cavebots | 76/77 (98.7%) | 73/77 (94.8%) | 0/77 (0.0%) | 64/77 (83.1%) | 55/77 (71.4%) | 29/77 (37.7%) |
| off_line | 171/177 (96.6%) | 101/177 (57.1%) | 0/177 (0.0%) | 0/177 (0.0%) | 0/177 (0.0%) | 166/177 (93.8%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 19 | 0 | 0 | 0 | 0 | 0 | 0/19 |
| blarglike | 95 | 0 | 0 | 0 | 0 | 0 | 0/95 |
| cavebots | 73 | 0 | 0 | 0 | 0 | 0 | 0/73 |
| off_line | 101 | 0 | 0 | 0 | 0 | 0 | 0/101 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 9 | 3.80s / 7.20s | 13.27s / 29.24s | 17.07s / 36.44s | N/A |
| blarglike | 33 | 4.20s / 5.40s | 36.07s / 52.14s | 40.07s / 57.54s | N/A |
| cavebots | 49 | 6.60s / 7.80s | 19.69s / 28.10s | 26.34s / 35.89s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 7 | 2 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 46 | 2 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0275 | 0.0325 | 0.0325 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0045 | 0.0072 | 0.0072 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0343 | 0.0372 | 0.0372 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0029 | 0.0074 | 176 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2460 | 0.5509 | 0.8626 | 176 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.1105 | 0.2733 | 0.2733 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 5.0000 | 176 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0034 | 0.0044 | 176 |
| asteroid_capitalist | Strategic request interval (P09) | 10.1471 | 10.3102 | 10.3102 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.7317 | 9.0474 | 9.0474 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.7611 | 9.0827 | 9.0827 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 125.7150 | 163.7431 | 185.3829 | 337 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.3600 | 131.9384 | 153.3109 | 176 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 144.0935 | 169.1269 | 185.3829 | 161 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `eea77e6d958546f7be275d4dde44c990`: 10.310s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0054, P03=0.0363, P04=0.0014, P05=0.0000, P06=0.3929, P07=0.2733, P08=2.0000, P08_processing_duration=0.0004, P09=10.3102, P10=6.7564, P11=6.7927, P12=141.2266, P12_agent_process=119.1134, P12_ppocr_worker_process=141.2266 | 1 |
| asteroid_capitalist | Delayed `3462f3f9accc421c8d5d6db95b7b3d5f`: 10.242s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0072, P03=0.0372, P04=0.0002, P05=0.0000, P06=0.2564, P07=0.2037, P08=4.0000, P08_processing_duration=0.0004, P09=10.2416, P10=7.8401, P11=7.8773, P12=158.4668, P12_agent_process=100.3887, P12_ppocr_worker_process=158.4668 | 1 |
| asteroid_capitalist | Delayed `7feec04a7e274cb8b853cce8f6ea7bae`: 10.186s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0047, P03=0.0353, P04=0.0002, P05=0.0000, P06=0.2317, P07=0.1502, P08=2.0000, P08_processing_duration=0.0004, P09=10.1860, P10=9.0474, P11=9.0827, P12=159.1555, P12_agent_process=100.4722, P12_ppocr_worker_process=159.1555 | 1 |
| asteroid_capitalist | Delayed `7f53a91edb7341dfabff2907760dc580`: 10.152s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0052, P03=0.0321, P04=0.0002, P05=0.0000, P06=0.2205, P07=0.1197, P08=4.0000, P08_processing_duration=0.0006, P09=10.1523, P10=7.8052, P11=7.8373, P12=148.3067, P12_agent_process=100.6497, P12_ppocr_worker_process=148.3067 | 1 |
| asteroid_capitalist | Delayed `21a329cc46d642cd844baf05153a3faa`: 10.148s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0035, P03=0.0343, P04=0.0002, P05=0.0000, P06=0.2025, P07=0.1132, P08=2.0000, P08_processing_duration=0.0020, P09=10.1480, P10=7.8265, P11=7.8608, P12=146.5105, P12_agent_process=101.1736, P12_ppocr_worker_process=146.5105 | 1 |
| asteroid_capitalist | Delayed `4151dbe2377043f787f1ade7c3dda1d0`: 10.146s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0043, P03=0.0349, P04=0.0002, P05=0.0000, P06=0.2557, P07=0.1105, P08=4.0000, P08_processing_duration=0.0006, P09=10.1461, P10=7.8063, P11=7.8411, P12=153.0727, P12_agent_process=100.6010, P12_ppocr_worker_process=153.0727 | 1 |
| asteroid_capitalist | Delayed `8618f5813fe24b6c8d372f0e834708cc`: 10.043s vs 10.000s | N/A | N/A | P01=0.0244, P02=0.0020, P03=0.0269, P04=0.0002, P05=0.0000, P06=0.1177, P07=0.0516, P08=3.0000, P08_processing_duration=0.0037, P09=10.0425, P10=3.3858, P11=3.4128, P12=156.5812, P12_agent_process=103.4146, P12_ppocr_worker_process=156.5812 | 1 |
| asteroid_capitalist | Delayed `b67b16ec73c648e78838cde9f2751d36`: 10.036s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0058, P03=0.0336, P04=0.0014, P05=0.0000, P06=0.4938, P07=0.0019, P08=4.0000, P08_processing_duration=0.0008, P09=10.0363, P10=7.7141, P11=7.7477, P12=144.4247, P12_agent_process=102.4642, P12_ppocr_worker_process=144.4247 | 1 |
| asteroid_capitalist | Delayed `27bfbaebc80e438bb7f8aa8fb02354e6`: 10.036s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0045, P03=0.0345, P04=0.0002, P05=0.0000, P06=0.2207, P07=0.0007, P08=2.0000, P08_processing_duration=0.0020, P09=10.0359, P10=6.5190, P11=6.5536, P12=145.0848, P12_agent_process=101.2832, P12_ppocr_worker_process=145.0848 | 1 |
| asteroid_capitalist | Delayed `4ca2e80cd9934d1cb9e8a79dd96af71a`: 10.031s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0025, P03=0.0294, P04=0.0003, P05=0.0000, P06=0.1799, P07=0.0006, P08=4.0000, P08_processing_duration=0.0029, P09=10.0305, P10=7.7317, P11=7.7611, P12=159.0243, P12_agent_process=101.4570, P12_ppocr_worker_process=159.0243 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0330 | 0.0361 | 0.0361 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0031 | 0.0044 | 0.0044 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0368 | 0.5172 | 0.5172 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0009 | 0.0032 | 210 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 14 |
| blarglike | Gameplay callback duration (P06) | 0.2607 | 0.8206 | 1.5818 | 210 |
| blarglike | Event loop scheduling delay (P07) | 0.0013 | 0.4754 | 0.4754 | 16 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 210 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0024 | 0.0040 | 210 |
| blarglike | Strategic request interval (P09) | 10.0456 | 10.5193 | 10.5193 | 15 |
| blarglike | Strategic inference duration (P10) | 7.2866 | 8.8283 | 8.8283 | 15 |
| blarglike | Total strategic request duration (P11) | 7.3223 | 8.9841 | 8.9841 | 15 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 139.0336 | 179.8306 | 411.4439 | 407 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.7030 | 160.6465 | 411.4439 | 210 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 157.1986 | 186.5961 | 204.1630 | 197 |
| blarglike | Delayed strategic requests | N/A | N/A | 14 | 14 |
| blarglike | Delayed `5e6805997aef45eb867adaf36a6c5c0d`: 10.519s vs 10.000s | N/A | N/A | P01=0.0361, P02=0.0037, P03=0.5172, P04=0.0003, P06=0.5127, P07=0.0013, P08=2.0000, P08_processing_duration=0.0002, P09=10.5193, P12=155.5513, P12_agent_process=100.1574, P12_ppocr_worker_process=155.5513 | 1 |
| blarglike | Delayed `4001113fd4ba4111bc57349fca904279`: 10.511s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0031, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.5127, P07=0.4754, P08=4.0000, P08_processing_duration=0.0015, P09=10.5105, P10=7.1445, P11=7.1791, P12=165.2765, P12_agent_process=100.0513, P12_ppocr_worker_process=165.2765 | 1 |
| blarglike | Delayed `c1972f2a91cc41b6bca1b700235adca5`: 10.428s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0044, P03=0.0377, P04=0.0003, P05=0.0000, P06=0.5059, P07=0.3895, P08=2.0000, P08_processing_duration=0.0002, P09=10.4277, P10=8.4724, P11=8.5101, P12=148.8734, P12_agent_process=101.1850, P12_ppocr_worker_process=148.8734 | 1 |
| blarglike | Delayed `1cb90ff1ba104eb7b17a1104ba01fca5`: 10.305s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0028, P03=0.0363, P04=0.0005, P05=0.0000, P06=0.4886, P07=0.2682, P08=3.0000, P08_processing_duration=0.0017, P09=10.3051, P10=7.6546, P11=7.6909, P12=144.7223, P12_agent_process=109.8037, P12_ppocr_worker_process=144.7223 | 1 |
| blarglike | Delayed `e1eb05987ddf43b1a266dfbcf58e661e`: 10.225s vs 10.000s | N/A | N/A | P01=0.0323, P02=0.0021, P03=0.0349, P04=0.0002, P05=0.0000, P06=0.4103, P07=0.1895, P08=3.0000, P08_processing_duration=0.0003, P09=10.2246, P10=6.3890, P11=6.4239, P12=141.2210, P12_agent_process=101.4911, P12_ppocr_worker_process=141.2210 | 1 |
| blarglike | Delayed `9a2172f320e94de4943e449e522df729`: 10.181s vs 10.000s | N/A | N/A | P01=0.0348, P02=0.0031, P03=0.0383, P04=0.0003, P05=0.0000, P06=0.1696, P07=0.1423, P08=3.0000, P08_processing_duration=0.0004, P09=10.1815, P10=7.8274, P11=7.8657, P12=176.1574, P12_agent_process=101.1233, P12_ppocr_worker_process=176.1574 | 1 |
| blarglike | Delayed `6449fdc016454f59a4b4854ca95ac586`: 10.157s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0042, P03=0.1558, P04=0.0005, P05=0.0000, P06=0.5170, P07=0.0004, P08=4.0000, P08_processing_duration=0.0012, P09=10.1569, P10=8.8283, P11=8.9841, P12=164.3499, P12_agent_process=100.3408, P12_ppocr_worker_process=164.3499 | 1 |
| blarglike | Delayed `4f394ca4f2fc4deabfad8d7a2541f3e9`: 10.046s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0032, P03=0.0368, P04=0.0032, P05=0.0000, P06=0.4675, P07=0.0076, P08=4.0000, P08_processing_duration=0.0003, P09=10.0456, P10=7.8449, P11=7.8818, P12=181.6889, P12_agent_process=100.0078, P12_ppocr_worker_process=181.6889 | 1 |
| blarglike | Delayed `32c5e49004bc47f4b49f86ecf718585d`: 10.043s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0041, P03=0.0379, P04=0.0003, P05=0.0000, P06=0.3244, P07=0.0043, P08=2.0000, P08_processing_duration=0.0002, P09=10.0433, P10=7.2400, P11=7.2779, P12=162.3814, P12_agent_process=100.5605, P12_ppocr_worker_process=162.3814 | 1 |
| blarglike | Delayed `625f680372ee4440be00e70704c955ab`: 10.040s vs 10.000s | N/A | N/A | P01=0.0358, P02=0.0027, P03=0.0387, P04=0.0003, P05=0.0000, P06=0.5176, P07=0.0003, P08=3.0000, P08_processing_duration=0.0014, P09=10.0397, P10=7.9741, P11=8.0128, P12=165.0841, P12_agent_process=100.1687, P12_ppocr_worker_process=165.0841 | 1 |
| blarglike | Delayed `c60d3649ea444bd3a7b2e8fc0d05890b`: 10.038s vs 10.000s | N/A | N/A | P01=0.0330, P02=0.0034, P03=0.0367, P04=0.0003, P05=0.0000, P06=0.4642, P07=0.0005, P08=2.0000, P08_processing_duration=0.0019, P09=10.0377, P10=7.8850, P11=7.9217, P12=177.9533, P12_agent_process=119.0810, P12_ppocr_worker_process=177.9533 | 1 |
| blarglike | Delayed `a13e46eb210f4625a705bc2840a97346`: 10.037s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0039, P03=0.0357, P04=0.0005, P05=0.0000, P06=0.1324, P07=0.0011, P08=2.0000, P08_processing_duration=0.0011, P09=10.0374, P10=7.2866, P11=7.3223, P12=168.4489, P12_agent_process=101.0591, P12_ppocr_worker_process=168.4489 | 1 |
| blarglike | Delayed `8a353087f9ee45e6a4b47c231c729b42`: 10.005s vs 10.000s | N/A | N/A | P01=0.0353, P02=0.0002, P03=0.0371, P04=0.0000, P05=0.0000, P06=0.1627, P07=0.0000, P08=2.0000, P08_processing_duration=0.0011, P09=10.0045, P10=4.2212, P11=4.2583, P12=148.7628, P12_agent_process=100.7919, P12_ppocr_worker_process=148.7628 | 1 |
| blarglike | Delayed `762f9f5b104b42a2a49955151d78104b`: 10.002s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0023, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.0418, P07=0.0006, P08=1.0000, P08_processing_duration=0.0011, P09=10.0017, P10=6.6055, P11=6.6404, P12=185.8353, P12_agent_process=104.4013, P12_ppocr_worker_process=185.8353 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0310 | 0.0356 | 0.0356 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0044 | 0.0068 | 0.0068 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0357 | 0.5862 | 0.5862 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0016 | 0.0034 | 178 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.2065 | 0.8207 | 0.9659 | 177 |
| cavebots | Event loop scheduling delay (P07) | 0.1372 | 0.5081 | 0.5081 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 177 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0018 | 0.0053 | 177 |
| cavebots | Strategic request interval (P09) | 10.1866 | 10.5875 | 10.5875 | 11 |
| cavebots | Strategic inference duration (P10) | 7.9504 | 9.1079 | 9.1079 | 11 |
| cavebots | Total strategic request duration (P11) | 7.9863 | 9.6940 | 9.6940 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 143.8651 | 194.6437 | 268.6368 | 332 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.0981 | 199.1365 | 236.3581 | 177 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 156.4661 | 180.0372 | 268.6368 | 155 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `8040e4d47eb2425a8fb29b189ded81d9`: 10.588s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0044, P03=0.5862, P04=0.0004, P05=0.0000, P06=0.1283, P07=0.0009, P08=1.0000, P08_processing_duration=0.0004, P09=10.5875, P10=9.1079, P11=9.6940, P12=185.6459, P12_agent_process=155.0116, P12_ppocr_worker_process=185.6459 | 1 |
| cavebots | Delayed `a00d88b0280547b1bda823b99c47446c`: 10.544s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0033, P03=0.0356, P04=0.0002, P05=0.0000, P06=0.5387, P07=0.5081, P08=2.0000, P08_processing_duration=0.0007, P09=10.5443, P10=7.9386, P11=7.9742, P12=145.3470, P12_agent_process=102.7788, P12_ppocr_worker_process=145.3470 | 1 |
| cavebots | Delayed `0f0ce4bfed1d400c95939401911811a1`: 10.350s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0046, P03=0.0374, P04=0.0003, P05=0.0000, P06=0.5288, P07=0.3116, P08=1.0000, P08_processing_duration=0.0003, P09=10.3496, P10=8.1998, P11=8.2372, P12=173.4863, P12_agent_process=103.6087, P12_ppocr_worker_process=173.4863 | 1 |
| cavebots | Delayed `309ccf6172a540d48f7d5909ec701e6e`: 10.255s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0033, P03=0.0356, P04=0.0003, P05=0.0001, P06=0.5337, P07=0.2178, P08=2.0000, P08_processing_duration=0.0008, P09=10.2546, P10=7.8637, P11=7.8993, P12=145.5523, P12_agent_process=103.4822, P12_ppocr_worker_process=145.5523 | 1 |
| cavebots | Delayed `5476ded6c8fb4944a5cb54f2ce31f23e`: 10.196s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0068, P03=0.0375, P04=0.0003, P05=0.0000, P06=0.5010, P07=0.1582, P08=3.0000, P08_processing_duration=0.0008, P09=10.1964, P10=9.0639, P11=9.1014, P12=165.9771, P12_agent_process=103.3583, P12_ppocr_worker_process=165.9771 | 1 |
| cavebots | Delayed `be329536a0a04328aa5f336c2a300c01`: 10.187s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0044, P03=0.0354, P04=0.0003, P06=0.1760, P07=0.1507, P08=3.0000, P08_processing_duration=0.0004, P09=10.1866, P12=173.8321, P12_agent_process=144.1566, P12_ppocr_worker_process=173.8321 | 1 |
| cavebots | Delayed `3a7b46ed227443739f7916926092854e`: 10.160s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0036, P03=0.0359, P04=0.0009, P05=0.0000, P06=0.5275, P07=0.1237, P08=1.0000, P08_processing_duration=0.0008, P09=10.1601, P10=7.9504, P11=7.9863, P12=167.4912, P12_agent_process=103.6921, P12_ppocr_worker_process=167.4912 | 1 |
| cavebots | Delayed `7fca4b60f8e44e16957c2860adb794e2`: 10.139s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0037, P03=0.1371, P04=0.0004, P05=0.0000, P06=0.5128, P07=0.0016, P08=3.0000, P08_processing_duration=0.0006, P09=10.1391, P10=7.9941, P11=8.1311, P12=171.1764, P12_agent_process=103.4665, P12_ppocr_worker_process=171.1764 | 1 |
| cavebots | Delayed `a0346c50d28f4a4193c7c0925c1548eb`: 10.035s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0051, P03=0.0333, P04=0.0010, P05=0.0000, P06=0.1298, P07=0.0011, P08=1.0000, P08_processing_duration=0.0011, P09=10.0348, P10=7.9952, P11=8.0284, P12=169.1406, P12_agent_process=100.1330, P12_ppocr_worker_process=169.1406 | 1 |
| cavebots | Delayed `a1754aa918464f0cb86615855c751bad`: 10.033s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0057, P03=0.0321, P04=0.0002, P05=0.0000, P06=0.5354, P07=0.0009, P08=2.0000, P08_processing_duration=0.0003, P09=10.0334, P10=6.6968, P11=6.7289, P12=160.2982, P12_agent_process=122.3408, P12_ppocr_worker_process=160.2982 | 1 |
| cavebots | Delayed `e2405cf2c96e42c898342d8f41791d34`: 10.033s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0051, P03=0.0320, P04=0.0005, P05=0.0000, P06=0.0988, P07=0.0007, P08=3.0000, P08_processing_duration=0.0002, P09=10.0332, P10=7.2682, P11=7.3001, P12=170.1586, P12_agent_process=102.2392, P12_ppocr_worker_process=170.1586 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0005 | 0.0005 | 18 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0014 | 0.0014 | 18 |
| off_line | Scheduled to inference submission (P03) | 0.0009 | 0.0017 | 0.0017 | 18 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0001 | 0.0005 | 355 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 12 |
| off_line | Gameplay callback duration (P06) | 0.0951 | 0.1931 | 0.2706 | 355 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0007 | 0.0007 | 18 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 355 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0007 | 0.0075 | 355 |
| off_line | Strategic request interval (P09) | 4.9800 | 10.0000 | 10.0000 | 17 |
| off_line | Strategic inference duration (P10) | 2.0393 | 3.3481 | 3.3481 | 18 |
| off_line | Total strategic request duration (P11) | 2.0401 | 3.3498 | 3.3498 | 18 |
| off_line | Agent/OCR worker CPU utilization (P12) | 126.8300 | 214.7464 | 294.1048 | 692 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.1051 | 131.6711 | 139.6840 | 355 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 166.0755 | 238.9630 | 294.1048 | 337 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2229 | 0 | 2229 | 0 |
| blarglike | 2597 | 0 | 2597 | 0 |
| cavebots | 1404 | 0 | 1404 | 0 |
| off_line | 1909 | 0 | 1909 | 0 |
