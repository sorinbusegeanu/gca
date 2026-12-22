# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score remained 0 throughout the 100-second episode. The visible game stayed on the title/menu screen; there is no evidence of entering gameplay, earning kills, or surviving in a run. Three short fire-only inputs were physically confirmed, but their impact is unmeasured. [uncertainty: the trace cannot establish why Play was not activated.]
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:616, gga-1:asteroid_capitalist:1940

#### Recovery

One start opportunity was marked started at 1.2s, but none was confirmed; no restart was recorded. Screenshots at 1.2s and later still show the Play menu, so start effectiveness was poor. No restart/failure cycle is evidenced.
Evidence: gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:104, gga-1:asteroid_capitalist:1940

#### Execution

Three confirmed executions used the same action: hold left mouse for 200ms, with no movement keys and aim at normalized (0.2, 0.5). All completed physically, but there are no assessed outcomes or objective-indicator changes, so effectiveness is unknown. No effective action pattern is demonstrated; repeating this fire-only input while the menu remained visible was ineffective at starting the game.
Evidence: 334ff041f39849c9979d240a0dabe04a, 81deb27d467d46b58d8f5ea8631962f2, d1e68a14b13b40aa81aeafd8e51afa2b, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:104

#### Strategic LLM

No strategic requests or responses occurred, so there is no strategic advice to assess or evidence of contribution.

#### OCR

No OCR regions or recognized failure messages were recorded; no failure instruction/message can be reported. The visible menu itself instructs the player to use WASD/arrows to move and the mouse to aim and shoot.
Evidence: gga-1:asteroid_capitalist:4

#### Memory

No strategic memory was recorded; useful or retained memory cannot be assessed.

#### Prioritized recommendations

1. Prioritize the visible Play button with a click, then verify a gameplay screen/state before issuing combat inputs; the run stayed at score 0 and the menu remained visible after the attempted start. (evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:1940)
2. Once gameplay is confirmed, follow the stated controls: steer with WASD/arrows while aiming at visible rival ships and holding fire. The current trace provides no evidence that stationary fire at a fixed aim point earns score. (evidence: gga-1:asteroid_capitalist:4, 334ff041f39849c9979d240a0dabe04a, 81deb27d467d46b58d8f5ea8631962f2, d1e68a14b13b40aa81aeafd8e51afa2b)
3. Add state/score checks after start and during play so a menu-stuck run is detected early and action outcomes can be correlated rather than left unknown. (evidence: gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:1940)

### blarglike

**Status:** complete

#### Gameplay

Score remained extremely low (final normalized 0.00222); screenshots show Floor 1 throughout sampled active frames, with score only 0–3. The agent moved through a cramped dungeon but did not reach stairs or demonstrate a sustained descent. Inputs were mostly long repeated direction chunks; since steps during animation are ignored and every move costs battery, this risks wasted or misdirected movement. Exact action effectiveness cannot be classified from the metrics because none of 157 executions has outcome assessments or pixel/score/resource evidence attached. [Observed; no causal attribution from screenshots alone.]
Evidence: gga-1:blarglike:172, gga-1:blarglike:328, gga-1:blarglike:960, gga-1:blarglike:1944

#### Recovery

One start was confirmed, but took 37.46 s; one restart was confirmed after 22.05 s, and a later restart opportunity was only marked started/unconfirmed. The trace also records a start attempt but only two confirmed start/restart events overall. Recovery was therefore slow and incompletely verified; whether the late unconfirmed restart actually began play is unknown.
Evidence: 61220f5b09a947bf83aa91aa91535c43, e305c33b766546b980dfed6db5dce270, ce23965b6f4f4daba3a950cf6987f274

#### Execution

All 157 script steps completed and were physically confirmed, with zero validation or execution failures. Effective pattern: directional inputs coincided with some battery-indicator changes and score progression, but per-action benefit is unmeasured. Ineffective/risky pattern: repeated 5–7-step chunks of the same direction (including diagonals) and repeated idle chunks; screenshots often show the player still on Floor 1, but do not establish which individual actions were wasted. Many calls last about 0.45–0.49 s, while each key-script step requests 200 ms; batching and animation may undermine precise one-grid-step control. [Hypothesis.]
Evidence: 02e1f3c938234a6e8157fd36a68d9a61, 941864280f9745e985d8255029bf0667, 81a5b30b59d743449b7a8c1cf3366deb, step_status_counts

#### Strategic LLM

No strategic requests or responses were recorded (0/0), so there is no strategic advice to assess or evidence that an LLM contributed.

#### OCR

No OCR text regions, recognized failure messages, or failure-message assessments were recorded. The game instructions specify that battery depletion ends a run and displays “== MISSION SUCCESS == Press 'R' to restart! ==”; no trace evidence confirms that this message was detected during the episode.

#### Memory

No strategic memory records were supplied. Useful memory retention or reuse cannot be established.

#### Prioritized recommendations

1. Replace fixed repeated-direction chunks with short, state-checked single-step movement: inspect player, walls, battery, nutrients, and stairs after each step; route toward nearby nutrients/batteries and then stairs while avoiding wall bumps. Confirm this improves score in a rerun. (evidence: gga-1:blarglike:172, gga-1:blarglike:328, gga-1:blarglike:960, gga-1:blarglike:1944)
2. Reduce start/restart latency and confirm lifecycle transitions promptly; avoid treating a restart as successful until a fresh active-game state is observed. (evidence: 61220f5b09a947bf83aa91aa91535c43, e305c33b766546b980dfed6db5dce270, ce23965b6f4f4daba3a950cf6987f274)
3. Add correlated before/after state measurements and outcome attribution for executions (especially battery, nutrients, floor, score, and player position) so effective versus ineffective actions and failure causes can be distinguished rather than inferred from pixel differences. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, current_state_metrics)
4. Use OCR/state recognition to detect the battery-depletion message and trigger the documented R restart, then verify the resulting run state. (evidence: gameplay_failure_metrics)

### cavebots

**Status:** complete

#### Gameplay

The run achieved only 89 seconds in its best battle (normalized 0.1483), then restarted near the end; the final raw score of 2 is the new battle’s early time, not a better result. The visible play pattern repeatedly clicked at fixed screen locations and issued movement/scroll keys, while the start and late screenshots show the Core tunnel still blocked by indestructible outer rock. Most actions lack measured outcome attribution, so specific success or failure beyond the visible messages is uncertain.
Evidence: gga-1:cavebots:4, gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992

#### Recovery

One restart was initiated at 95.4 s and its PLAY click physically completed, but restart metrics report 0 confirmed starts and 1 unconfirmed opportunity. The score trace resets from 89 to 0 and reaches 2, consistent with a new battle, though the metrics do not confirm this as a successful restart. No earlier restart or confirmed start is recorded.
Evidence: 890a4991b16c4cd28bcfa9d2ec121436, health-step-316, health-step-321, health-step-326

#### Execution

Execution delivery was generally reliable: 98 completed steps, no validation or execution failures, and one pending/unverified click at the trace end. Repeated fixed-position clicks (including long clusters) and repeated Arrow/W movement inputs are prominent. Screenshots show unsuccessful dig attempts with “can't dig here” / “Unreachable block”; the late view identifies an “Outer block (indestructible).” The fixed-click pattern is therefore ineffective when aimed at those blocks, but other individual actions cannot be classified as effective/ineffective from the available measurements.
Evidence: gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992, 08ebfb2227ca48efa9d9bfac98cc2f58, 5056c934850b4d81822453f1fe909367

#### Strategic LLM

No strategic LLM requests, responses, or recommendations were recorded, so recommendation quality or contribution cannot be assessed.

#### OCR

No OCR or structured failure-message metrics were captured, despite visible screenshot text. The screenshots directly show “Error: can't dig here,” “Unreachable block,” and “Outer block (indestructible)”; causal interpretation is limited to the displayed message and target context.
Evidence: gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992

#### Memory

No strategic memory entries were recorded. No retained/useful memory can be established from this trace.

#### Prioritized recommendations

1. Stop repeating clicks on unreachable or indestructible blocks; use contextual hints and select reachable diggable blocks adjacent to open tunnel space, then verify the resulting state before continuing. (evidence: gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992)
2. Prioritize the objective loop—dig out, gather resources, and build generators, turrets, and bot factories—rather than prolonged unverified movement/click repetition; verify resources and structures after each action. (evidence: gga-1:cavebots:4, gga-1:cavebots:748, gga-1:cavebots:996, gga-1:cavebots:1456)
3. After defeat, confirm the battle-result screen and successful PLAY transition promptly; do not spend the final seconds on an unverified restart, since a new battle resets its survival clock. (evidence: 890a4991b16c4cd28bcfa9d2ec121436, health-step-316, health-step-321, health-step-326)
4. Add state/outcome checks for repeated action batches and capture OCR/failure text so actions can be tied to score, resource, or structure changes; this run has no assessed execution outcomes and no OCR records. (evidence: gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992)

### off_line

**Status:** complete

#### Gameplay

Low result: final raw score 38 (normalized 0.0487). Score rose in three short bursts, then stopped increasing after about 23.6 s despite the episode continuing to 100 s. Screenshots show the player on the green line during active play, but repeated deaths/returns to the title screen interrupted progress. Exact causes of deaths and the long final inactivity are not established by correlated outcome metrics.
Evidence: gga-1:off_line:140, gga-1:off_line:204, gga-1:off_line:276, gga-1:off_line:484, stop-final

#### Recovery

Space was physically executed three times and the trace records one start opportunity, but start/restart metrics report 0 confirmed and 1 unconfirmed start; no restart count is recorded. Screenshots show active play at 7 s, then title screens at 10.2, 13.8, and 99 s. Recovery appears to resume play after early title-screen states, but its effectiveness and the cause of the final title-screen stall remain uncertain.
Evidence: start-space-165039e8bac4, gga-1:off_line:140, gga-1:off_line:204, gga-1:off_line:276, gga-1:off_line:1980

#### Execution

All 58 eligible script steps completed with physical confirmation and no validation or execution failures. Repeated short key holds (typically 200 ms) included Up, Left, Down, and diagonal combinations; trace metrics do not correlate these executions to score, health, or visual outcomes, so none can be classified as effective or ineffective. The score trend suggests some gameplay progress occurred during active periods, but does not attribute it to particular inputs. There is no evidence that the 75-second no-input interval was checked or acted upon.
Evidence: cpu-keys-63779fc5954c, cpu-keys-60ad2e8680f4, cpu-keys-9ae8860a1337, cpu-keys-f74ef074e994, cpu-keys-5bd2143e7c80, stop-final

#### Strategic LLM

No strategic requests, responses, findings, or recommendations were recorded; strategic contribution cannot be assessed beyond its absence in this run.

#### OCR

No OCR-recognized text or detected failure messages were recorded. Screenshots visibly contain the instruction to press Space to start and explain staying on the green line, collecting blue squares, and avoiding orange squares; no specific failure message is evidenced.
Evidence: gga-1:off_line:4, gga-1:off_line:204, gga-1:off_line:1980

#### Memory

No strategic memory entries were recorded. Whether any useful information was retained elsewhere is unknown.

#### Prioritized recommendations

1. Add active-state monitoring and recovery: when the title screen returns, verify state and issue Space, then confirm that gameplay resumed; investigate why the final title-screen state persisted from roughly 24 s to the end. (evidence: gga-1:off_line:484, gga-1:off_line:1980, start-space-165039e8bac4)
2. Replace repeated unverified key patterns with short, observation-guided steering corrections that keep the player centered on the green line; explicitly assess before/after state and score so useful patterns can be identified. Current evidence does not establish which direction sequence works best. (evidence: gga-1:off_line:140, gga-1:off_line:420, gameplay_outcome_metrics)
3. Use the blue healing squares when safely reachable and avoid orange squares, as specified by the game instructions; verify pickup/avoidance effects in subsequent observations rather than assuming pixel changes prove causation. (evidence: gga-1:off_line:4, gga-1:off_line:140, gga-1:off_line:420)
4. Instrument and act on inactivity: the 75-second no-input interval coincides with a flat score, so resume observation and control promptly instead of allowing the run to remain idle. (evidence: stop-final)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Across all games, physical inputs were mostly delivered reliably, but outcome instrumentation was effectively absent: deterministic metrics report zero score/resource/state records and zero per-execution outcome associations. This prevents separating useful actions from wasted ones and weakens score-directed iteration.
- OCR/failure-message capture and strategic requests were absent across all games, including Cavebots where screenshots visibly show actionable errors; lifecycle tracking also left several starts/restarts unconfirmed.
- Screenshot evidence was sparse relative to candidate observations (8 sampled per game); evidence must be treated as snapshots, not proof that a particular input caused a visual or score change.

### Game-specific problems

- Asteroid Capitalist: never left the Play menu; score stayed 0 despite three confirmed fire-only inputs. Start handling failed to activate/verify play. [gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1940]
- Blarglike: score remained tiny and sampled views stayed on Floor 1; long repeated direction/idle chunks risked wasted movement and battery. Start/restart confirmation was slow or incomplete. [gga-1:blarglike:172, gga-1:blarglike:1944, 61220f5b09a947bf83aa91aa91535c43, ce23965b6f4f4daba3a950cf6987f274]
- Cavebots: survival peaked at 89s (normalized 0.1483), then late restart reset the survival score. Repeated clicks targeted blocks reported as unreachable or indestructible; one final click was pending. [gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992, 890a4991b16c4cd28bcfa9d2ec121436]
- Off Line: score reached 38 by 23.6s and then remained flat to 100s; sampled screens show returns to title, while a long idle period went unchecked. Death causes and steering effectiveness remain unproven. [gga-1:off_line:276, gga-1:off_line:484, gga-1:off_line:1980]

### Transferable gameplay knowledge

- Use a verified state transition as a gate: confirm active gameplay after start/restart before continuing with game actions. [gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1940, gga-1:off_line:4, gga-1:off_line:1980]
- Short, observation-guided actions with checks are preferable to fixed repeated input batches when movement costs resources, steps can be ignored during animations, targets can be unreachable, or survival depends on positioning. [gga-1:blarglike:172, gga-1:cavebots:748, gga-1:cavebots:1992, gga-1:off_line:140]
- Use explicit game instructions and visible feedback as actionable information, but confirm effects with state/score measurements rather than attributing results from pixels alone. [gga-1:asteroid_capitalist:4, gga-1:blarglike:172, gga-1:cavebots:1980, gga-1:off_line:4]
- The strongest observed scoring run is Cavebots at 0.1483 normalized, but its plateau near 89s and late reset indicate that preserving the current run is more valuable than restarting near the time limit. [gga-1:cavebots:1980, gga-1:cavebots:1992]

### Script consolidation decisions

- Consolidate repeated directional and idle scripts into parameterized primitives (direction/key set, duration, optional target/state precondition); retain short durations and feedback checkpoints rather than encoding long blind sequences. [02e1f3c938234a6e8157fd36a68d9a61, 941864280f9745e985d8255029bf0667, cpu-keys-63779fc5954c, cpu-idle-a77f8b3e4821]
- For Cavebots, replace numerous fixed-coordinate click variants with a target-aware click primitive that requires reachability/diggability evidence and checks the displayed result; keep start/restart clicks distinct from gameplay clicks. [gga-1:cavebots:748, gga-1:cavebots:1992, 890a4991b16c4cd28bcfa9d2ec121436]
- Keep game-specific policies separate: controls and objectives differ, and no script outcome evidence supports merging their gameplay sequences. Consolidate only low-level input/lifecycle mechanics, not strategy. [gga-1:asteroid_capitalist:4, gga-1:blarglike:172, gga-1:cavebots:4, gga-1:off_line:4]

### Prioritized recommendations

- P1 — Fix lifecycle gating and recovery confirmation: click the visible Asteroid Play control; verify active state after all starts/restarts; detect Off Line title returns and resume promptly; avoid Cavebots restart near episode end unless the result justifies it. [gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1940, gga-1:off_line:484, gga-1:off_line:1980, 890a4991b16c4cd28bcfa9d2ec121436]
- P2 — Cavebots: stop clicking unreachable/indestructible blocks; select reachable diggable targets and verify resource/build progress. This has the clearest directly evidenced ineffective behavior and the highest current normalized score baseline to improve. [gga-1:cavebots:748, gga-1:cavebots:1980, gga-1:cavebots:1992, gga-1:cavebots:996, gga-1:cavebots:1456]
- P3 — Blarglike: replace repeated direction chunks with single-step route decisions that account for walls, battery, nutrients, and stairs; confirm whether the route yields floor/score progress. [gga-1:blarglike:172, gga-1:blarglike:328, gga-1:blarglike:1944]
- P4 — Off Line: monitor for title/inactive state and flat score, then resume; steer with short corrections informed by the green-line, blue-square, and orange-square instructions. Treat steering benefits as hypotheses until measured. [gga-1:off_line:4, gga-1:off_line:484, gga-1:off_line:1980]
- P5 — Asteroid Capitalist: establish Play activation and gameplay verification before testing movement plus aimed fire; stationary fire at a fixed aim point has no demonstrated score benefit. [gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:24, 334ff041f39849c9979d240a0dabe04a]
- P6 — Add score/resource/state capture and OCR-to-action attribution, then compare short controlled variants across reruns; instrumentation is prerequisite to reliably ranking gameplay changes. [gameplay_outcome_metrics, objective_indicator_metrics, current_state_metrics, gameplay_failure_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v330-20261222_214408-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v330-20261222_214408-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 38 change(s) across Battery: 12 increased and 26 decreased; maximum values changed in 0 reading(s); 38 change(s) overlap verified script executions. Progress attribution: 0 passive, 33 action-associated, and 5 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## cavebots — v330-20261222_214408-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 1 action-associated, and 8 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

## off_line — v330-20261222_214408-gcastarter_r01_04_off_line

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
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 37.46s | 22.05s | 29.76s | 2 | 1 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | N/A | N/A | N/A | 0 | 1 |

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
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| cavebots | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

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
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
