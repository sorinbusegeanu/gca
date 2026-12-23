# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $590 by 69.4s, then the run ended; after a restart the final score was $80 at 100s (normalized score 0.1024). Early play was unproductive: score stayed at zero through 17.6s. Several long stretches plateaued, including $590 from 69.4–91s. Evidence does not establish why the score reset or whether the final $80 was a new-run score versus another display transition. Outcomes are under-assessed: 0/20 eligible executions have classified outcomes, so most action effectiveness remains uncertain. A notable exception: a 200ms down+fire action had +$120 recorded, while another identical action later showed -$110; the causal attribution is uncertain. [gga-1:asteroid_capitalist:516, gga-1:asteroid_capitalist:564, gga-1:asteroid_capitalist:1992]
Evidence: health-step-51, health-step-66, health-step-221, health-step-296, stop-final, 9d039851dddb45108251da3a68fdae6c, 5d6fadf95b394272bd7699ef9d6e369a, gga-1:asteroid_capitalist:516, gga-1:asteroid_capitalist:564, gga-1:asteroid_capitalist:1992

#### Recovery

One start was confirmed, taking 7.30s on average; no restart was counted by lifecycle metrics. A Play click was later executed at 84.8s, and subsequent frames show gameplay again, but there is no restart-confirmed metric and the execution record has no score delta. Treat restart effectiveness as likely but not proven. The terminal menu is visibly evidenced at 85.4s and the game is active again by 99.0s; the score after restart is $80. [gga-1:asteroid_capitalist:1708, gga-1:asteroid_capitalist:1980]
Evidence: 473beca53b5f4dd29900c696b00f9680, ee5e0b9ebcab4ad5ab9936c5ea2b78ee, gga-1:asteroid_capitalist:1708, gga-1:asteroid_capitalist:1980

#### Execution

Physical inputs were generally confirmed (33 verified steps; 30/31 eligible physical executions measured), but 9 proposed scripts failed validation and were rejected. Actions included repeated stationary fire/aiming, a long up+fire burst, and later down+fire; action outcome coverage is insufficient for broad effectiveness claims. The 3s up+fire burst coincided with score growth during that period, but this does not prove it caused the gains. [f2405f53b7c24bdb8f72ee4cd0a67641, health-step-146, health-step-221]
Evidence: f2405f53b7c24bdb8f72ee4cd0a67641, 2dc46cb124ee40178e7da40cbcad5c2f, script_execution, health-step-146, health-step-221

#### Strategic LLM

Strategic calls were valid but costly: 10 responses, mean latency 6.35s (p95 8.67s), plus one unanswered request. Many recommendations were stale by execution (8/10 spatial recommendations stale); source-to-execution delay median was 17.29s and p95 35.30s. Guidance correctly referenced mouse aiming, continuous fire, and WASD movement, but repeatedly reused fixed aim coordinates and did not adapt fast enough to changing enemy positions or score plateaus. Recommendation contribution is mixed/uncertain: one short down+fire execution coincided with +$120, while aim-up-fire and later identical down+fire had negative measured deltas. These are correlations, not proven causality. [d664892d1c7747c7838956486d4b3e51, 9d039851dddb45108251da3a68fdae6c, 920382c634764f3e8a39295307a967b2, 5d6fadf95b394272bd7699ef9d6e369a]
Evidence: d664892d1c7747c7838956486d4b3e51, c8d2a6ef6bd24945814882f499be9e23, 7fa58b5e7e9c4bce87d2a40934a6d500, b7d277c6e3a04b9baeca6c1d9cfd1671, d8780f9600884824b8c4cc08658dca95, 9d039851dddb45108251da3a68fdae6c, 920382c634764f3e8a39295307a967b2, 5d6fadf95b394272bd7699ef9d6e369a

#### OCR

The menu instructions clearly say to use WASD/arrow keys to move and aim/shoot with the mouse; the objective text offers a bounty for opposing company ships. No failure messages were detected, but 2,315 OCR regions were recognized and all awaited strategic classification, so absence of detected failures is not proof that no meaningful messages occurred. OCR also frequently misread score/lives glyphs, making trace score metrics more reliable than isolated OCR text. [gga-1:asteroid_capitalist:104, gga-1:asteroid_capitalist:148]
Evidence: gga-1:asteroid_capitalist:104, gga-1:asteroid_capitalist:148, gga-1:asteroid_capitalist:1508

#### Memory

Strategic memory preserved useful scene summaries: eight initial lives, enemies/asteroids, player location, and the need to aim/fire while moving; later it noted low lives and enemy clusters. However, stored history contained pending/unverified records and stale source frames, and the retained advice did not reliably turn into adaptive execution. No durable retained-memory outcome beyond this run is shown, so retention across runs is unknown. [d664892d1c7747c7838956486d4b3e51, c8d2a6ef6bd24945814882f499be9e23, b7d277c6e3a04b9baeca6c1d9cfd1671]
Evidence: d664892d1c7747c7838956486d4b3e51, c8d2a6ef6bd24945814882f499be9e23, b7d277c6e3a04b9baeca6c1d9cfd1671, d8780f9600884824b8c4cc08658dca95

#### Prioritized recommendations

1. Reduce strategic-action latency and enforce freshness: act promptly on current frames, then re-observe and retarget; avoid executing spatial recommendations after long queued delays. (evidence: d664892d1c7747c7838956486d4b3e51, c8d2a6ef6bd24945814882f499be9e23, recommendation_freshness_metrics)
2. Use short movement-plus-fire bursts with score/lives checks, and stop or change direction when score stalls or drops; do not repeat fixed aim coordinates without confirming current targets. (evidence: health-step-221, health-step-276, 9d039851dddb45108251da3a68fdae6c, 5d6fadf95b394272bd7699ef9d6e369a, gga-1:asteroid_capitalist:1412)
3. Improve script validation and outcome instrumentation: reject fewer usable control variants, and classify executions using paired score/lives changes so effective versus harmful patterns can be learned rather than inferred from pixels. (evidence: script_execution, gameplay_outcome_metrics, objective_indicator_metrics)
4. When the menu appears, confirm restart via a fresh active-game state and ensure the restarted run receives enough remaining time to earn score. (evidence: ee5e0b9ebcab4ad5ab9936c5ea2b78ee, gga-1:asteroid_capitalist:1708, gga-1:asteroid_capitalist:1980)

### blarglike

**Status:** complete

#### Gameplay

Very poor run: score stayed at 1 (floor 1 × one nutrient) and normalized score was 0.0. Battery reached 0 without descending. Movement was repetitive and often did not improve objective state; some battery pickups did help, but nutrients remained at 1. Outcomes were not systematically adjudicated (0/85 assessed), so individual moves cannot reliably be labeled effective/ineffective beyond observed resource and score changes.
Evidence: gga-1:blarglike:1988, gga-1:blarglike:1996, gga-1:blarglike:712, gga-1:blarglike:1628, gga-1:blarglike:1968

#### Recovery

Start succeeded once in 1.41 s. Restart succeeded once, but took 6.95 s. The restart action was ArrowDown rather than the stated R key; it nevertheless led to a confirmed restart, so its mechanism is uncertain. The subsequent run also ended at zero battery; no second restart is recorded.
Evidence: c32f97715d6b40bf9a070e94edfb593b, f49ebb245148457e89c3e318c11226ee, b04d9b51312d4ccf978ad80ccb4c7ba9

#### Execution

Physical execution was reliable (106 completed; 0 mismatch/failed), but strategy often issued repeated directions without checking whether they helped. Examples include five-right and five-up repeated-action clusters, and a long ten-down cluster. Battery changes confirm some useful pickups (e.g., +5 and +28), while many subsequent moves spent battery without score or nutrient change. Do not equate pixel changes with progress. Wall bumps are plausible but not proven from these metrics.
Evidence: 024bb8940b024cf99eb32bcbd38f4d41, 75dad53ee607425fb396de427d9d5e77, ed29c77ec6234bd5804a9b3f521c80aa, 9ab607c3c26c4ca8bca9b76ebacd42ff, a2a52ef6789745ba8ea49a6580b69d5b, ff4c6cdad2b045cda4a4ad37a91cf27e, 81cdd8f79dab472d853cd7840bf9e08d, 49ce414654ad447598a34d25f2ad8072, e0471ec3dcb44ff5bf08dcd846af322f

#### Strategic LLM

Recommendations recognized the correct mechanics and general priorities (battery, flowers, then stairs), but were not translated into an effective route. They repeatedly recommended generic cardinal moves from stale observations; median source-to-execution delay was 30.4 s, and scripts were repeatedly selected from the same recommendation. One finding correctly identified nearby stairs and low battery, yet later action patterns still failed to reach them. Strategic calls were frequent and costly in latency (mean 6.49 s; 14 delayed requests); one request was unanswered. Contribution to score was not demonstrated.
Evidence: fd351f8fe7ec44b3b0ebcaaf3ccc4cfe, 576a99b5aec74d1a9233701891e09346, 0cef879d45db4069be30721b6a0d2f20, ca136ea866a14b1ba1e1ad6d06d92638, e809514e7e9c423e89c256a617b2c210, 952cef74a1af4c5cb7c5b8e9db5b360f

#### OCR

OCR captured useful resource/status text, including battery 0/50 and nutrients 1, and recognized “Ooof”/“==” near depleted states. However, 2,436 recognized message regions were all awaiting strategic assessment; none were classified as failure messages. OCR also produced noisy symbol readings and truncated status text, so map-object interpretations and the exact terminal message remain uncertain. Deterministic state shows battery 0 while lifecycle was still marked active at the latest state.
Evidence: gga-1:blarglike:600, gga-1:blarglike:1928, gga-1:blarglike:1988

#### Memory

Useful retained knowledge: move costs battery, flowers add nutrients, batteries restore power, score is floor × nutrients, and stairs advance the floor. But later findings drifted in player/object positions and sometimes contradicted earlier status; the same stale resource priorities persisted. No evidence demonstrates that memory improved score or was successfully used to adapt the route.
Evidence: fd351f8fe7ec44b3b0ebcaaf3ccc4cfe, 576a99b5aec74d1a9233701891e09346, 019040a79c0246d5a5b8c601d5e7fadd, 7d0f90c407ae4c3a94fb0a7389248e01

#### Prioritized recommendations

1. Use a closed-loop grid route: localize player and targets, pick a reachable battery/flower/stairs target, move one step, then re-observe and verify resource/map change before continuing. Stop repeating a direction when it yields no confirmed progress. (evidence: gga-1:blarglike:712, gga-1:blarglike:1628, gga-1:blarglike:1968, gga-1:blarglike:1996)
2. Optimize the floor objective explicitly: gather nutrients and enough batteries to preserve movement budget, then reach stairs before battery depletion. Prefer reachable high-value items and avoid exploratory detours when battery is low. (evidence: gga-1:blarglike:1988, gga-1:blarglike:712, gga-1:blarglike:1628)
3. Make strategic recommendations short-lived and state-grounded: refresh on current observations, prioritize one concrete target, and avoid replaying generic scripts from observations tens of seconds old. Reduce unnecessary LLM calls or use faster local action selection between meaningful state changes. (evidence: 576a99b5aec74d1a9233701891e09346, 0cef879d45db4069be30721b6a0d2f20, ca136ea866a14b1ba1e1ad6d06d92638, 952cef74a1af4c5cb7c5b8e9db5b360f)
4. Treat battery 0 / “Ooof” as terminal-or-near-terminal, classify OCR messages promptly, and issue the documented R restart only after confirming the end state; verify the restarted battery/status before resuming. (evidence: gga-1:blarglike:1928, gga-1:blarglike:1988, f49ebb245148457e89c3e318c11226ee)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized) of a possible 600 s; the run was still active at 99.8 s, so this is a capped-window result, not a confirmed defeat. The agent opened a narrow tunnel but did not establish a defensive base: Iron remained 0, Stone 2, and no turret construction is evidenced. Early repeated clicks on the same UI locations and later tunnel digging/movement into indestructible or unreachable terrain consumed much of the run. Energy rose from 20 to 25, but this alone does not establish that the repeated generator attempts succeeded.
Evidence: gga-1:cavebots:4, gga-1:cavebots:648, gga-1:cavebots:860, gga-1:cavebots:1996, gga-1:cavebots:stop-final, health-step-1, health-step-336

#### Recovery

Start/restart effectiveness cannot be evaluated: start_count and restart_count are 0, with no recorded opportunities. The UI was active by the first screenshot, but the trace does not confirm a PLAY action or a battle restart. The game remained active at the end of the 100 s window; no defeat or restart is recorded.
Evidence: gga-1:cavebots:4, gga-1:cavebots:1996, stop-final

#### Execution

Physical execution was generally reliable (78 completed steps; no execution failures), but validation rejected 13 scripts, including many named dig scripts and move_core_right. Effective-looking patterns: the multi-step eastward dig and right-click movement led to later camera/tunnel context changes, and Energy rose during the run; direct action-to-score causality is not shown. Ineffective patterns: repeated dig clicks at fixed coordinates produced recurrent “can't dig here” / “Unreachable block” messages; repeated build_generator presses at the same coordinates showed no confirmed resource cost/build outcome; scrolling changed view but did not advance the objective. 72 eligible actions have no assessed outcomes, so effectiveness attribution remains limited. One terminal dig action was pending/unconfirmed.
Evidence: 0154de54592447a58980c7b6106c0d87, 118f798b8fa2414a94efd1256476732d, 8cd81413ed144ddeaa191d38d1d44996, 72933efd23c54ae99faac44faedebc43, 55f6d164a3674c00ad66908c813e1898, gameplay_outcome_metrics, script_execution

#### Strategic LLM

There were 12 requests and 11 responses, with mean response latency 7.69 s; 38 correlated executions were mostly spatially stale (33 stale, 1 uncertain). Advice had useful high-level mechanics—dig adjacent blocks, avoid indestructible terrain, gather resources, build defenses—but did not translate into a coherent, verified build-and-defend sequence. Recommendations reused old coordinates long after the view/state changed; repeated dig scripts and a factory/generator plan were not checked against outcomes. The evidence does not establish whether specific buildings were successfully placed.
Evidence: strategic_llm, recommendation_freshness_metrics, 5f7cc909fcf64253a798adb43a96832b, 0435f20e4f514267b1385c41201b573e, 2c018a6fb57647e8b76693a7bd856f08, 25bf5dded3824caeaa84e6c57de73dd8

#### OCR

OCR captured actionable instructions/errors: “Hover over things to get contextual hints,” “Unreachable block,” “Error: can't dig here,” “Outer block (indestructible),” “>> RMB to move here,” “Harvesters collect it,” and “A flagman that can dig.” The repeated dig errors are material feedback that the selected target was invalid/unreachable, yet similar clicks continued. Failure metrics report zero detected/classified failures because OCR messages were not strategically classified; therefore the recognized error messages must not be treated as absent.
Evidence: gga-1:cavebots:96, gga-1:cavebots:324, gga-1:cavebots:552, gga-1:cavebots:828, gga-1:cavebots:1592, gga-1:cavebots:1996, gameplay_failure_metrics

#### Memory

Strategic memory retained useful mechanics and initial spatial/resource observations, including the adjacency constraint and indestructible block warning. It was not reliably updated with execution outcomes: later memory still treated stale positions as current, repeatedly recommended digging/moving into invalid areas, and did not resolve whether generator/factory actions succeeded. Thus memory was retained but only partly useful; uncertainty remains about actual structures because the trace lacks a verified placement outcome.
Evidence: 5f7cc909fcf64253a798adb43a96832b, 0435f20e4f514267b1385c41201b573e, dfd4589bf0d14bca9d4ccbf8e202fbe0, 25bf5dded3824caeaa84e6c57de73dd8, fe51c0c16d844050bfb7873b59e71710, strategic_memory

#### Prioritized recommendations

1. Add an outcome-gated action loop: after each dig/build/move, refresh the view and verify target/result; on “can't dig here,” “unreachable,” or indestructible feedback, stop repeating that coordinate and choose a currently adjacent valid block. This directly addresses the clearest repeated wasted-action pattern. (evidence: gga-1:cavebots:828, gga-1:cavebots:1696, gga-1:cavebots:1996, input_activity, gameplay_outcome_metrics)
2. Reduce spatial recommendation staleness: refresh observations before executing spatial scripts and expire coordinates after camera movement or intervening actions. Current recommendations often executed 15–35 s after their source and were marked stale. (evidence: recommendation_freshness_metrics, dfd4589bf0d14bca9d4ccbf8e202fbe0, fe51c0c16d844050bfb7873b59e71710)
3. Prioritize an explicitly verified economy/defense sequence—confirm a generator, harvest resource availability, then build turrets and/or bot production before spending the remaining time on exploratory digging. Do not infer generator success from Energy increases, which may be passive. (evidence: game_context, objective_indicator_metrics, gga-1:cavebots:648, gga-1:cavebots:1412, strategic_memory)
4. Replace repeated fixed-location build and scroll batches with short, state-aware actions. The trace contains five generator attempts at one coordinate and long camera-scroll stretches without confirmed objective progress. (evidence: input_activity, 31ec1a9d0be04172a33da74d48592059, 72933efd23c54ae99faac44faedebc43, 3f9c5ae140c7410e805b21b9d5ff1f86)
5. Improve tracking/assessment of starts, score-bearing battle state, and action outcomes so future runs can distinguish unopened/restarted battles, genuine survival duration, and successful versus ineffective actions. This run has no start/restart records and 0% assessed eligible executions. (evidence: start_restart_metrics, benchmark_score, gameplay_outcome_metrics)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0576). The run briefly reached a high score of 45, but long stretches ended in a game-over/start screen and later attempts peaked at 24 and 21 before the final displayed score remained 7. The trace provides no per-action outcome attribution, so individual keys cannot be confidently labeled effective or ineffective. Repeated short directional holds and combined directions are observed; their causal effect is unknown.
Evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:880, gga-1:off_line:1128, gga-1:off_line:1384, gga-1:off_line:1644, gga-1:off_line:1980, gga-1:off_line:1992, health-step-196, health-step-206, health-step-276, health-step-286, health-step-361, gameplay_outcome_metrics

#### Recovery

Start succeeded once in about 0.80 s. Thirteen restarts were recorded, averaging 2.90 s; 12 were confirmed and one was still unconfirmed at the trace end. Recovery was repeated frequently, with one restart taking about 9.03 s. Faster restart recognition and avoiding premature/repeated restarts may recover some play time; whether restart delay itself reduced score is uncertain.
Evidence: c903856227e74fc28d1ea2cf10eb6dae, fb92b305dec6439aa0dff45fb544f2bb, e7d1d02c2f834a3ea74f3b9b0d36807c, start_restart_metrics, gga-1:off_line:1992

#### Execution

Action delivery was mostly reliable: 182 steps completed and one was unverified, with no validation or execution failures. Metrics identify repeated identical holds (including ArrowRight and ArrowDown+ArrowRight), but pixel-only changes cannot establish benefit or harm. The run contains 13 restarts; repeated Space inputs occurred, though their exact success timing beyond aggregate restart metrics is uncertain.
Evidence: script_execution, start_restart_metrics, input_activity, gameplay_outcome_metrics

#### Strategic LLM

There were 17 strategic requests and 7 responses, with no reported failures or timeouts; latency averaged 1.59 s. No strategic findings or correlated executions were recorded, so strategic recommendation quality and contribution to score cannot be assessed. Significant game instructions were present, but no strategic assessment is recorded as retaining or applying them.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics, gameplay_failure_metrics

#### OCR

OCR repeatedly recognized the key rules: remain on the green line, avoid orange squares, collect blue healing squares, and score is time on the line. There were 1,845 recognized regions but zero detected failure messages; most text is repeated screen copy, not evidence of actionable failure feedback. The initial and late screenshots show the title/start screen, while gameplay screenshots show the line and colored squares; OCR alone does not establish why each death occurred.
Evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:1128, gga-1:off_line:1992, gameplay_failure_metrics

#### Memory

No strategic memory entries were supplied or recorded. Therefore useful or retained memory cannot be verified; the trace does not show whether prior knowledge was used across restarts.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. Replace repeated open-loop directional holds with short, visually checked steering corrections that explicitly keep the player on the green line, avoid orange hazards, and collect blue healing squares when safe. Validate action effects against score/health or clear before/after state; current trace cannot attribute success to specific keys. (evidence: gga-1:off_line:212, gga-1:off_line:880, input_activity, gameplay_outcome_metrics)
2. Improve restart handling: confirm the game-over/start state before pressing Space, then verify the active run promptly. Reduce the long restart outlier and avoid duplicate start attempts unless state confirms they are needed. (evidence: start_restart_metrics, gga-1:off_line:1128, gga-1:off_line:1980, gga-1:off_line:1992)
3. Add objective-aware feedback and assessment: expose score/health changes and classify gameplay outcomes after actions. Current objective indicator metrics and assessed execution outcomes are both zero, leaving the controller unable to learn which steering patterns work from this trace. (evidence: objective_indicator_metrics, gameplay_outcome_metrics, current_state_metrics)
4. Have strategic responses produce concise, actionable, state-grounded steering guidance and ensure responses are harvested/associated with executions. Only 7 of 17 strategic requests have responses, and none are correlated to action outcomes here; contribution remains unknown. (evidence: strategic_llm, recommendation_freshness_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- All four games show outcome-assessment gaps: deterministic execution is usually confirmed, but the controller cannot consistently connect actions to objective/resource changes. Pixel changes alone must not be treated as progress. [gameplay_outcome_metrics, objective_indicator_metrics]
- Strategic recommendations are often stale before execution: median source-to-execution delay is 17.3s in Asteroid Capitalist, 30.4s in Blarglike, and 22.7s in Cavebots; many spatial Cavebots/Asteroid recommendations are explicitly marked stale. [recommendation_freshness_metrics]
- OCR text is recognized but rarely classified: thousands of regions per game await assessment despite actionable instructions or errors. Reported zero detected failures therefore does not mean zero failure feedback. [gameplay_failure_metrics, gga-1:cavebots:828, gga-1:off_line:4]
- Long action/recommendation queues and generic repeats waste play time; several games show repeated stale directions, while Off Line records 13 restarts. Keep actions short and re-observe between meaningful decisions. [input_activity, recommendation_freshness_metrics, start_restart_metrics]
- Benchmark interpretation needs lifecycle-aware state: Asteroid Capitalist’s score drops after a menu/restart, and Off Line’s final score is not the best run; current/final score alone can obscure episode progress. [health-step-221, health-step-286, gga-1:asteroid_capitalist:1708, gga-1:off_line:1992]

### Game-specific problems

- Asteroid Capitalist: normalized score 0.1024; long zero-score opening and a 590 plateau, followed by a menu/restart and final 80. Nine scripts were rejected; most execution outcomes are unassessed, so the apparent gains from movement/fire bursts are not causal evidence. [health-step-51, health-step-221, health-step-296, stop-final, script_execution]
- Blarglike: normalized score 0.0, score 1, nutrients 1, and battery 0 at the end. Confirmed movement did not yield a reliable route to resources or stairs; repeated directions and stale recommendations persisted. [gga-1:blarglike:712, gga-1:blarglike:1988, gga-1:blarglike:1996]
- Cavebots: normalized score 0.165, still active at the 100s cap, but no verified defensive/economic progression; Stone and Iron were 0 in latest state. Thirteen scripts were rejected, and invalid/unreachable dig feedback did not stop repeated fixed-coordinate attempts. [gga-1:cavebots:300, gga-1:cavebots:1996, script_execution]
- Off Line: normalized score 0.0576 despite a transient high score of 45; repeated short runs/restarts ended at 7. The trace has no assessed outcomes or objective-indicator coverage, so steering effectiveness and death causes remain unknown. [health-step-196, health-step-206, health-step-286, health-step-361, objective_indicator_metrics]

### Transferable gameplay knowledge

- Use the game’s own instructions as policy: mouse aim plus WASD movement and firing in Asteroid Capitalist; gather nutrients/resources and reach stairs in Blarglike; dig only reachable adjacent blocks and verify builds in Cavebots; stay on the line, avoid orange hazards, and collect blue healing in Off Line. [gga-1:asteroid_capitalist:104, gga-1:off_line:4, gga-1:cavebots:324, gga-1:blarglike:712]
- A verified input is not a verified game effect. Require objective/resource or state confirmation before labeling a script successful, and avoid causal claims from coincident pixel or score changes. [script_execution, gameplay_outcome_metrics]
- State-grounded short actions transfer better than long fixed batches: refresh position/targets after movement, resource changes, camera changes, or lifecycle transitions. [recommendation_freshness_metrics, input_activity]

### Script consolidation decisions

- Asteroid Capitalist: consolidate validated controls into a small parameterized aim/move/fire set; retire near-duplicate fixed-coordinate variants and fix validation failures before expanding the library. Keep restart/play separate and require active-state confirmation. [script_changes, script_execution]
- Blarglike: consolidate cardinal movement and exploration into one-step parameterized actions; eliminate repeated named variants that differ only by direction/duration, and gate repetition on observed resource/map change. [script_changes, script_execution]
- Cavebots: replace the large coordinate-specific dig-script family with a small validated set of primitives—inspect/current target, adjacent dig, move core, scroll, build—with target coordinates supplied from fresh state. Keep construction actions distinct and verify placement/resources. [script_changes, script_execution]
- Off Line: retain compact start/restart and directional movement primitives; do not add fixed steering macros until action outcomes are instrumented. Use short parameterized corrections rather than repeated combined-key sequences. [script_execution, start_restart_metrics]

### Prioritized recommendations

- P1 — Add a universal closed-loop controller: execute one short action, inspect fresh state, compare score/resources/objective indicators, and continue only on verified progress. On explicit errors or unchanged state, invalidate the target/action. This directly addresses the most repeated waste and offers the broadest score upside. [gameplay_outcome_metrics, gga-1:cavebots:828, gga-1:blarglike:1996]
- P2 — Reduce strategic queue latency and expire stale spatial advice; act on current observations and replan after intervening actions. Prioritize this especially for Blarglike and Cavebots, where stale recommendations were repeatedly replayed, and Asteroid Capitalist, where spatial recommendations were mostly stale. [recommendation_freshness_metrics]
- P3 — Apply game-specific objective policies: Blarglike should budget battery for nutrient collection and stairs; Cavebots should verify economy/resource access before spending time on defense; Off Line should prioritize line occupancy, hazard avoidance, then safe healing; Asteroid Capitalist should retarget and change movement/fire pattern when score stalls. [gga-1:blarglike:1988, gga-1:cavebots:1996, gga-1:off_line:4, health-step-221]
- P4 — Fix script validation and lifecycle handling: reduce rejected variants in Asteroid Capitalist/Cavebots; confirm terminal/menu state before restart; verify restart success and reserve sufficient active gameplay time. Off Line’s frequent restarts and Asteroid Capitalist’s uncertain restart transition make this score-relevant. [script_execution, start_restart_metrics, gga-1:asteroid_capitalist:1708, gga-1:off_line:1992]
- P5 — Improve measurement before tuning: capture per-action paired score/resource/objective outcomes and classify OCR instructions/errors; distinguish game-over, restart, and active-run score in benchmark summaries. This enables evidence-based pruning rather than optimizing on pixel changes or uncertain correlations. [gameplay_outcome_metrics, gameplay_failure_metrics, benchmark_score]

## Deterministic evidence and metrics

## asteroid_capitalist — v3316-20261223_023237-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2315; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2315.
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

- Average findings length: 81.2 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3316-20261223_023237-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 74 change(s) across Battery: 7 increased and 67 decreased; maximum values changed in 0 reading(s); 74 change(s) overlap verified script executions. Progress attribution: 0 passive, 67 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2436; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2436.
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

- Average findings length: 87.9 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3316-20261223_023237-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 11 change(s) across Energy: 9 increased and 2 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 1 passive, 6 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1427; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1427.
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

- Average findings length: 96.4 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3316-20261223_023237-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1845; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1845.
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
| asteroid_capitalist | 7.30s | N/A | 7.30s | 1 | 0 |
| blarglike | 1.41s | 6.95s | 4.18s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 2.90s | 2.75s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 183 | 138 | 0 | 0 | 0 |
| blarglike | 216 | 136 | 293 | 0 | 0 |
| cavebots | 188 | 0 | 310 | 0 | 0 |
| off_line | 365 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/20 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/85 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/72 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/108 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 30/31 (96.8%) | 20/31 (64.5%) | 11/31 (35.5%) | 0/31 (0.0%) | 0/31 (0.0%) | 20/31 (64.5%) |
| blarglike | 94/94 (100.0%) | 85/94 (90.4%) | 55/94 (58.5%) | 0/94 (0.0%) | 80/94 (85.1%) | 42/94 (44.7%) |
| cavebots | 74/75 (98.7%) | 72/75 (96.0%) | 0/75 (0.0%) | 63/75 (84.0%) | 54/75 (72.0%) | 34/75 (45.3%) |
| off_line | 179/182 (98.4%) | 108/182 (59.3%) | 0/182 (0.0%) | 0/182 (0.0%) | 0/182 (0.0%) | 173/182 (95.1%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 20 | 0 | 0 | 0 | 0 | 0 | 0/20 |
| blarglike | 85 | 0 | 0 | 0 | 0 | 0 | 0/85 |
| cavebots | 72 | 0 | 0 | 0 | 0 | 0 | 0/72 |
| off_line | 108 | 0 | 0 | 0 | 0 | 0 | 0/108 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 10 | 3.20s / 7.80s | 12.88s / 27.90s | 17.29s / 35.30s | N/A |
| blarglike | 23 | 4.40s / 6.60s | 26.17s / 42.00s | 30.37s / 47.00s | N/A |
| cavebots | 38 | 6.40s / 7.40s | 16.67s / 27.84s | 22.69s / 34.24s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 8 | 2 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 33 | 1 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0277 | 0.0332 | 0.0332 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0043 | 0.0052 | 0.0052 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0317 | 0.2258 | 0.2258 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0023 | 0.0080 | 183 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2320 | 0.4966 | 0.8349 | 183 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0015 | 0.3135 | 0.3135 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 5.0000 | 183 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0030 | 0.0104 | 183 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0629 | 10.3462 | 10.3462 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.1564 | 8.6729 | 8.6729 | 10 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.1877 | 8.8986 | 8.8986 | 10 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 124.6028 | 164.9715 | 184.3517 | 351 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.3371 | 130.9742 | 163.9340 | 183 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 142.9830 | 171.8336 | 184.3517 | 168 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `b7d277c6e3a04b9baeca6c1d9cfd1671`: 10.346s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0044, P03=0.0317, P04=0.0002, P05=0.0000, P06=0.3414, P07=0.3135, P08=2.0000, P08_processing_duration=0.0004, P09=10.3462, P10=7.8626, P11=7.8943, P12=137.5824, P12_agent_process=111.0273, P12_ppocr_worker_process=137.5824 | 1 |
| asteroid_capitalist | Delayed `7fa58b5e7e9c4bce87d2a40934a6d500`: 10.270s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0043, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.2815, P07=0.2336, P08=2.0000, P08_processing_duration=0.0026, P09=10.2698, P10=8.6030, P11=8.6384, P12=134.2492, P12_agent_process=99.7312, P12_ppocr_worker_process=134.2492 | 1 |
| asteroid_capitalist | Delayed `3a14c0cb2ab042aeb7a712dd48dcffbe`: 10.227s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0040, P03=0.2258, P04=0.0002, P05=0.0000, P06=0.2041, P07=0.0005, P08=2.0000, P08_processing_duration=0.0019, P09=10.2271, P10=8.6729, P11=8.8986, P12=147.5559, P12_agent_process=101.2145, P12_ppocr_worker_process=147.5559 | 1 |
| asteroid_capitalist | Delayed `a107c75bbf5142ebb9eefc39634f9925`: 10.210s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0047, P03=0.0383, P04=0.0002, P05=0.0000, P06=0.2374, P07=0.1709, P08=3.0000, P08_processing_duration=0.0005, P09=10.2100, P10=6.1514, P11=6.1897, P12=164.9715, P12_agent_process=116.7578, P12_ppocr_worker_process=164.9715 | 1 |
| asteroid_capitalist | Delayed `d664892d1c7747c7838956486d4b3e51`: 10.090s vs 10.000s | N/A | N/A | P01=0.0252, P02=0.0024, P03=0.0282, P04=0.0002, P05=0.0000, P06=0.1184, P07=0.0974, P08=2.0000, P08_processing_duration=0.0005, P09=10.0902, P10=2.8005, P11=2.8287, P12=171.9905, P12_agent_process=102.6085, P12_ppocr_worker_process=171.9905 | 1 |
| asteroid_capitalist | Delayed `97c1028b788f42dcbd108569561adb12`: 10.036s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0039, P03=0.0322, P04=0.0002, P05=0.0000, P06=0.2001, P07=0.0025, P08=4.0000, P08_processing_duration=0.0021, P09=10.0356, P10=5.9942, P11=6.0264, P12=131.4842, P12_agent_process=101.2827, P12_ppocr_worker_process=131.4842 | 1 |
| asteroid_capitalist | Delayed `095dd916c9d2497c840e0b35997f3574`: 10.033s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0052, P03=0.0308, P04=0.0002, P06=0.2151, P07=0.0015, P08=2.0000, P08_processing_duration=0.0009, P09=10.0332, P12=162.9314, P12_agent_process=116.3470, P12_ppocr_worker_process=162.9314 | 1 |
| asteroid_capitalist | Delayed `d8780f9600884824b8c4cc08658dca95`: 10.033s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0048, P03=0.0312, P04=0.0014, P05=0.0000, P06=0.2916, P07=0.0012, P08=3.0000, P08_processing_duration=0.0005, P09=10.0328, P10=8.4330, P11=8.4643, P12=143.4816, P12_agent_process=100.5679, P12_ppocr_worker_process=143.4816 | 1 |
| asteroid_capitalist | Delayed `fee8819f9b444e0e9086faeb30604672`: 10.032s vs 10.000s | N/A | N/A | P01=0.0252, P02=0.0047, P03=0.0310, P04=0.0021, P05=0.0000, P06=0.4844, P07=0.0005, P08=2.0000, P08_processing_duration=0.0002, P09=10.0321, P10=6.4502, P11=6.4812, P12=149.8562, P12_agent_process=104.8936, P12_ppocr_worker_process=149.8562 | 1 |
| asteroid_capitalist | Delayed `c8d2a6ef6bd24945814882f499be9e23`: 10.032s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0029, P03=0.0311, P04=0.0004, P05=0.0000, P06=0.1152, P07=0.0003, P08=2.0000, P08_processing_duration=0.0002, P09=10.0318, P10=8.4582, P11=8.4893, P12=152.5773, P12_agent_process=101.6626, P12_ppocr_worker_process=152.5773 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0336 | 0.0360 | 0.0360 | 17 |
| blarglike | Strategic prompt construction (P02) | 0.0032 | 0.0049 | 0.0049 | 17 |
| blarglike | Scheduled to inference submission (P03) | 0.0365 | 0.0398 | 0.0398 | 17 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0041 | 216 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 15 |
| blarglike | Gameplay callback duration (P06) | 0.2051 | 0.8051 | 0.9164 | 216 |
| blarglike | Event loop scheduling delay (P07) | 0.0009 | 0.3196 | 0.3196 | 17 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 3.0000 | 4.0000 | 216 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0023 | 0.0072 | 216 |
| blarglike | Strategic request interval (P09) | 10.0389 | 10.3585 | 10.3585 | 16 |
| blarglike | Strategic inference duration (P10) | 7.4087 | 9.8738 | 9.8738 | 16 |
| blarglike | Total strategic request duration (P11) | 7.4446 | 9.9115 | 9.9115 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 137.7076 | 194.7430 | 212.6314 | 418 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.6444 | 166.4149 | 208.4475 | 216 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 160.1305 | 196.1305 | 212.6314 | 202 |
| blarglike | Delayed strategic requests | N/A | N/A | 14 | 14 |
| blarglike | Delayed `e809514e7e9c423e89c256a617b2c210`: 10.358s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0024, P03=0.0377, P04=0.0003, P05=0.0000, P06=0.4888, P07=0.3196, P08=3.0000, P08_processing_duration=0.0019, P09=10.3585, P10=9.8738, P11=9.9115, P12=154.6319, P12_agent_process=100.8644, P12_ppocr_worker_process=154.6319 | 1 |
| blarglike | Delayed `a1f230c5918746b389a00264dda3542d`: 10.315s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0029, P03=0.0334, P04=0.0003, P05=0.0000, P06=0.4865, P07=0.2806, P08=4.0000, P08_processing_duration=0.0012, P09=10.3150, P10=7.4694, P11=7.5029, P12=179.5412, P12_agent_process=101.2393, P12_ppocr_worker_process=179.5412 | 1 |
| blarglike | Delayed `7d0f90c407ae4c3a94fb0a7389248e01`: 10.305s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0049, P03=0.0392, P04=0.0004, P05=0.0000, P06=0.5320, P07=0.2651, P08=3.0000, P08_processing_duration=0.0023, P09=10.3047, P10=7.5292, P11=7.5684, P12=192.8425, P12_agent_process=115.2132, P12_ppocr_worker_process=192.8425 | 1 |
| blarglike | Delayed `0cef879d45db4069be30721b6a0d2f20`: 10.253s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0028, P03=0.0378, P04=0.0003, P05=0.0000, P06=0.4817, P07=0.2152, P08=3.0000, P08_processing_duration=0.0001, P09=10.2534, P10=6.5944, P11=6.6322, P12=148.6391, P12_agent_process=101.2799, P12_ppocr_worker_process=148.6391 | 1 |
| blarglike | Delayed `f8fcbb5e196d49e8acf77e001f9a22ae`: 10.041s vs 10.000s | N/A | N/A | P01=0.0360, P02=0.0036, P03=0.0398, P04=0.0006, P05=0.0000, P06=0.1812, P07=0.0004, P08=3.0000, P08_processing_duration=0.0013, P09=10.0410, P10=6.8596, P11=6.8994, P12=183.0627, P12_agent_process=100.6491, P12_ppocr_worker_process=183.0627 | 1 |
| blarglike | Delayed `64f5b0d4c9f14722bdb7bd830ba4588a`: 10.040s vs 10.000s | N/A | N/A | P01=0.0339, P02=0.0041, P03=0.0383, P04=0.0007, P05=0.0000, P06=0.4803, P07=0.0005, P08=3.0000, P08_processing_duration=0.0018, P09=10.0395, P10=7.3480, P11=7.3864, P12=181.9303, P12_agent_process=100.2409, P12_ppocr_worker_process=181.9303 | 1 |
| blarglike | Delayed `b35dae7600aa4cecaddf84b1367076b4`: 10.039s vs 10.000s | N/A | N/A | P01=0.0345, P02=0.0032, P03=0.0380, P04=0.0003, P06=0.1477, P07=0.0006, P08=3.0000, P08_processing_duration=0.0013, P09=10.0394, P10=5.6802, P11=5.7182, P12=200.7170, P12_agent_process=166.4149, P12_ppocr_worker_process=200.7170 | 1 |
| blarglike | Delayed `9f378a3ca3dd488ca2a167ca5859e689`: 10.039s vs 10.000s | N/A | N/A | P01=0.0336, P02=0.0038, P03=0.0377, P04=0.0004, P05=0.0000, P06=0.5156, P07=0.0009, P08=3.0000, P08_processing_duration=0.0002, P09=10.0390, P10=7.5581, P11=7.5958, P12=175.8350, P12_agent_process=108.6753, P12_ppocr_worker_process=175.8350 | 1 |
| blarglike | Delayed `ca136ea866a14b1ba1e1ad6d06d92638`: 10.039s vs 10.000s | N/A | N/A | P01=0.0336, P02=0.0034, P03=0.0373, P04=0.0003, P05=0.0000, P06=0.5141, P07=0.0008, P08=3.0000, P08_processing_duration=0.0002, P09=10.0388, P10=7.5161, P11=7.5534, P12=173.9184, P12_agent_process=100.0332, P12_ppocr_worker_process=173.9184 | 1 |
| blarglike | Delayed `c4180736bc1c46ff801fdbc961a8f391`: 10.038s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0043, P03=0.0363, P04=0.0005, P05=0.0000, P06=0.1944, P07=0.0010, P08=2.0000, P08_processing_duration=0.0011, P09=10.0379, P10=7.5081, P11=7.5445, P12=181.5762, P12_agent_process=100.8770, P12_ppocr_worker_process=181.5762 | 1 |
| blarglike | Delayed `cc48f690004847a4bd6b3a9f434aceac`: 10.038s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0031, P03=0.0346, P04=0.0002, P05=0.0000, P06=0.1710, P07=0.0026, P08=3.0000, P08_processing_duration=0.0004, P09=10.0377, P10=7.7958, P11=7.8304, P12=159.6532, P12_agent_process=122.0192, P12_ppocr_worker_process=159.6532 | 1 |
| blarglike | Delayed `019040a79c0246d5a5b8c601d5e7fadd`: 10.037s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0038, P03=0.0365, P04=0.0002, P05=0.0000, P06=0.4902, P07=0.0005, P08=3.0000, P08_processing_duration=0.0005, P09=10.0374, P10=7.6475, P11=7.6839, P12=167.0597, P12_agent_process=100.3847, P12_ppocr_worker_process=167.0597 | 1 |
| blarglike | Delayed `952cef74a1af4c5cb7c5b8e9db5b360f`: 10.035s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0037, P03=0.0334, P04=0.0003, P06=0.1707, P07=0.0012, P08=3.0000, P08_processing_duration=0.0010, P09=10.0355, P12=178.8338, P12_agent_process=121.8953, P12_ppocr_worker_process=178.8338 | 1 |
| blarglike | Delayed `fd351f8fe7ec44b3b0ebcaaf3ccc4cfe`: 10.001s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0023, P03=0.0324, P04=0.0004, P05=0.0000, P06=0.0384, P07=0.0005, P08=2.0000, P08_processing_duration=0.0011, P09=10.0012, P10=7.2074, P11=7.2398, P12=179.4809, P12_agent_process=104.2477, P12_ppocr_worker_process=179.4809 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0294 | 0.0372 | 0.0372 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0043 | 0.0089 | 0.0089 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0355 | 0.4950 | 0.4950 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0020 | 0.0040 | 188 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1764 | 0.8270 | 0.8970 | 188 |
| cavebots | Event loop scheduling delay (P07) | 0.0011 | 0.5055 | 0.5055 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 188 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0020 | 0.0073 | 188 |
| cavebots | Strategic request interval (P09) | 10.0373 | 10.5426 | 10.5426 | 11 |
| cavebots | Strategic inference duration (P10) | 7.8320 | 9.0652 | 9.0652 | 11 |
| cavebots | Total strategic request duration (P11) | 7.8690 | 9.5601 | 9.5601 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 145.7297 | 196.8569 | 212.9053 | 354 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.4029 | 198.0821 | 201.4120 | 188 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.2966 | 191.4653 | 212.9053 | 166 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `9786fe0869a4431c87bf3e1beb97de6a`: 10.543s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0060, P03=0.0365, P04=0.0002, P05=0.0001, P06=0.5098, P07=0.5055, P08=2.0000, P08_processing_duration=0.0011, P09=10.5426, P10=7.2370, P11=7.2735, P12=150.6821, P12_agent_process=104.1933, P12_ppocr_worker_process=150.6821 | 1 |
| cavebots | Delayed `4dacaee36f204993a51d936a1efffbf8`: 10.496s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0089, P03=0.4950, P04=0.0002, P05=0.0000, P06=0.5376, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.4961, P10=9.0652, P11=9.5601, P12=168.4737, P12_agent_process=117.8680, P12_ppocr_worker_process=168.4737 | 1 |
| cavebots | Delayed `c2eced8a09d84079be59ef9b1627792f`: 10.141s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0052, P03=0.0371, P04=0.0013, P05=0.0000, P06=0.3137, P07=0.1030, P08=2.0000, P08_processing_duration=0.0009, P09=10.1407, P10=7.8320, P11=7.8690, P12=159.2384, P12_agent_process=99.8049, P12_ppocr_worker_process=159.2384 | 1 |
| cavebots | Delayed `fe51c0c16d844050bfb7873b59e71710`: 10.038s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0044, P03=0.0368, P04=0.0021, P05=0.0000, P06=0.1123, P07=0.0006, P08=2.0000, P08_processing_duration=0.0019, P09=10.0379, P10=7.8789, P11=7.9157, P12=170.1778, P12_agent_process=103.2046, P12_ppocr_worker_process=170.1778 | 1 |
| cavebots | Delayed `2c018a6fb57647e8b76693a7bd856f08`: 10.037s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0036, P03=0.0352, P04=0.0004, P05=0.0000, P06=0.5056, P07=0.0016, P08=2.0000, P08_processing_duration=0.0014, P09=10.0374, P10=8.8764, P11=8.9116, P12=166.0923, P12_agent_process=172.3766, P12_ppocr_worker_process=166.0923 | 1 |
| cavebots | Delayed `0435f20e4f514267b1385c41201b573e`: 10.037s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0064, P03=0.0359, P04=0.0003, P05=0.0000, P06=0.5014, P07=0.0006, P08=1.0000, P08_processing_duration=0.0004, P09=10.0373, P10=7.8382, P11=7.8741, P12=167.9754, P12_agent_process=117.8336, P12_ppocr_worker_process=167.9754 | 1 |
| cavebots | Delayed `dfd4589bf0d14bca9d4ccbf8e202fbe0`: 10.037s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0033, P03=0.0347, P04=0.0013, P05=0.0000, P06=0.5165, P07=0.0014, P08=2.0000, P08_processing_duration=0.0007, P09=10.0366, P10=7.1273, P11=7.1621, P12=165.5038, P12_agent_process=103.7064, P12_ppocr_worker_process=165.5038 | 1 |
| cavebots | Delayed `6b860343fc0e4c528835ed644abf056c`: 10.036s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0052, P03=0.0344, P04=0.0003, P06=0.5351, P07=0.0009, P08=1.0000, P08_processing_duration=0.0009, P09=10.0358, P12=166.9845, P12_agent_process=102.9275, P12_ppocr_worker_process=166.9845 | 1 |
| cavebots | Delayed `25bf5dded3824caeaa84e6c57de73dd8`: 10.034s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0034, P03=0.0325, P04=0.0012, P05=0.0000, P06=0.1267, P07=0.0011, P08=3.0000, P08_processing_duration=0.0007, P09=10.0342, P10=7.6646, P11=7.6971, P12=174.6757, P12_agent_process=100.8643, P12_ppocr_worker_process=174.6757 | 1 |
| cavebots | Delayed `c9b93a7d1fd0496fbd8780eb558faa98`: 10.033s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0041, P03=0.0317, P04=0.0002, P05=0.0000, P06=0.4939, P07=0.0011, P08=3.0000, P08_processing_duration=0.0004, P09=10.0332, P10=7.8865, P11=7.9182, P12=166.8296, P12_agent_process=113.3402, P12_ppocr_worker_process=166.8296 | 1 |
| cavebots | Delayed `1c452799d50444d3975a2242260409a6`: 10.032s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0037, P03=0.0291, P04=0.0002, P05=0.0000, P06=0.1558, P07=0.0026, P08=2.0000, P08_processing_duration=0.0011, P09=10.0322, P10=7.2118, P11=7.2409, P12=193.6296, P12_agent_process=100.5635, P12_ppocr_worker_process=193.6296 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0006 | 0.0006 | 17 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0013 | 0.0013 | 17 |
| off_line | Scheduled to inference submission (P03) | 0.0009 | 0.0017 | 0.0017 | 17 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0003 | 365 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 7 |
| off_line | Gameplay callback duration (P06) | 0.0932 | 0.2026 | 0.2732 | 365 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0087 | 0.0087 | 17 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 365 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0007 | 0.0046 | 365 |
| off_line | Strategic request interval (P09) | 4.8042 | 10.0139 | 10.0139 | 16 |
| off_line | Strategic inference duration (P10) | 2.0603 | 4.2650 | 4.2650 | 17 |
| off_line | Total strategic request duration (P11) | 2.0614 | 4.2666 | 4.2666 | 17 |
| off_line | Agent/OCR worker CPU utilization (P12) | 123.5908 | 235.4622 | 340.2094 | 711 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.0358 | 133.0486 | 173.7266 | 365 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 171.5406 | 251.7937 | 340.2094 | 346 |
| off_line | Delayed strategic requests | N/A | N/A | 3 | 3 |
| off_line | Delayed `a1968fea534d4f298d725f386161ea9e`: 10.014s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0002, P03=0.0008, P04=0.0000, P06=0.1119, P07=0.0000, P08=2.0000, P08_processing_duration=0.0002, P09=10.0139, P10=2.0435, P11=2.0443, P12=115.0415, P12_agent_process=106.7518, P12_ppocr_worker_process=115.0415 | 1 |
| off_line | Delayed `0b45157acc3a46c092fdb819f0743ed2`: 10.010s vs 10.000s | N/A | N/A | P01=0.0003, P02=0.0003, P03=0.0010, P04=0.0000, P05=0.0000, P06=0.1597, P07=0.0087, P08=2.0000, P08_processing_duration=0.0002, P09=10.0098, P10=2.1120, P11=2.1130, P12=120.6393, P12_agent_process=100.6857, P12_ppocr_worker_process=120.6393 | 1 |
| off_line | Delayed `096286d2906a41c381c5d73cd1d242e8`: 10.000s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0013, P03=0.0017, P04=0.0001, P06=0.0960, P07=0.0008, P08=1.0000, P08_processing_duration=0.0004, P09=10.0001, P10=4.2650, P11=4.2666, P12=188.1687, P12_agent_process=132.3438, P12_ppocr_worker_process=188.1687 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2315 | 0 | 2315 | 0 |
| blarglike | 2436 | 0 | 2436 | 0 |
| cavebots | 1427 | 0 | 1427 | 0 |
| off_line | 1845 | 0 | 1845 | 0 |
