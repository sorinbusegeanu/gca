# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score rose from $0 to $310 by 53 s, then stopped increasing through 68.6 s; the final screenshot at 99.4 s shows $0, consistent with a reset/new run after losing the first run’s progress, though the exact reset mechanism is uncertain. The player survived the first phase with lives decreasing from eight to one, while enemies remained numerous. The evidence supports early kill progress but not per-action attribution.
Evidence: health-step-1, health-step-256, health-step-316, health-step-321, stop-final, gga-1:asteroid_capitalist:332, gga-1:asteroid_capitalist:1112, gga-1:asteroid_capitalist:1988

#### Recovery

One start opportunity was recorded at 1.2 s, but start metrics report it unconfirmed; no restart opportunity was counted. A Play click was physically completed at 79.0–80.0 s, but the supplied evidence does not confirm that it restarted gameplay. Avoid concluding restart succeeded from the click or later screen alone.
Evidence: 478f19d37afb42c3ab8211506cbf56a5, 2a4f9285ea23423197fcb08400d79a36

#### Execution

All 146 eligible actions were physically executed and confirmed, with no validation or execution failures. Firing (left mouse, sometimes paired with movement) was present in productive periods; score nevertheless plateaued while many repeated movement/fire actions continued. Because outcome assessment has 0% score/health/resource-change coverage per execution, the trace cannot establish which action patterns were effective or ineffective individually. The long 29.4 s no-input interval after 70.6 s also left apparent play time unused.
Evidence: step_status_counts, gameplay_outcome_metrics, input_activity, health-step-71, health-step-316

#### Strategic LLM

12 strategic requests produced 11 responses and one unanswered request; average latency was 4.33 s (p95 4.83 s). No strategic findings or correlated recommendation-to-action measurements were recorded, so recommendation quality or contribution to score is unknown.
Evidence: strategic_llm, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were supplied. Consequently, there is no evidence of a specific failure instruction/message or its role in the run.
Evidence: gameplay_failure_metrics, representative_ocr_messages

#### Memory

No strategic memory entries were recorded, so useful or retained memory cannot be assessed from this episode.
Evidence: strategic_memory

#### Prioritized recommendations

1. Use state-aware aiming and sustained fire at visible opponents; periodically verify score movement and retarget when it plateaus. The run earned $310 early but showed no further score gain after 53 s, while firing continued; this is a promising optimization target, not proof that firing caused the earlier gains. (evidence: health-step-256, health-step-316, input_activity, gga-1:asteroid_capitalist:1112)
2. Add a verified recovery loop: after apparent death/menu return, detect the menu, click Play, then confirm in-game HUD/activity before continuing. The recorded restart click lacks confirmation and the final screenshot shows $0. (evidence: 478f19d37afb42c3ab8211506cbf56a5, 2a4f9285ea23423197fcb08400d79a36, gga-1:asteroid_capitalist:1988)
3. Replace long blind/repeated action batches with shorter state-checked bursts and capture per-action score/health changes. This should expose whether aim and movement patterns are helping, and avoid spending the 29.4 s no-input interval without verified recovery. (evidence: gameplay_outcome_metrics, input_activity, step_status_counts)

### blarglike

**Status:** complete

#### Gameplay

Score stalled at 1 for most of the run, rose to 2 around 65.6 s, then remained 2; the player stayed on Floor 1 and the battery fell from 50 to 5 by the final representative frame. This indicates poor progress toward the objective: few nutrients and no observed descent. Exact action effectiveness is unclassified (0 executions assessed); pixel changes alone do not establish pickups or successful movement. Screens show the player’s position changing during play, while the HUD still shows Floor 1 and low battery near the end.
Evidence: gga-1:blarglike:104, gga-1:blarglike:728, gga-1:blarglike:1240, gga-1:blarglike:1992, health-step-246, stop-final

#### Recovery

One start was confirmed, taking about 14.5 s; there was no restart opportunity or restart. No failure message was detected or OCR-recognized, so end-state failure text and restart behavior cannot be assessed. The trace also has no explicit terminal/failure-state record.
Evidence: b4151de22505484f8a25adb471a4fb12

#### Execution

Physical inputs were mostly delivered (78 completed steps; no execution failures), but the run had 8 script-validation failures and one pending/unverified physical step. Inputs included many repeated cardinal moves and multi-key combinations. Repeated left/down/exploration sequences are candidates for ineffective or wasteful movement, but outcomes are not deterministically assessed; the strongest supported concern is resource burn without score growth, not proof that particular moves bumped walls. One initial 8.6 s no-input interval also merits review.
Evidence: 09ddfd37e7a44e4081d2f3e1362068c4, a6734039ec634f76b237f83f2c39423f, explore_left, explore_down, cpu-keys-60ad2e8680f4

#### Strategic LLM

Strategic advice correctly recalled the scoring rule, battery cost, and need to collect nutrients/batteries then descend, but contribution was weak: responses averaged 7.57 s (p95 8.68 s), one request went unanswered, and repeated recommendations remained generic despite battery dropping from 30 to 8 and the player position changing. The proposed routes/scripts were not reliably grounded in a current path; one recommendation called for a nearby battery while later actions continued long directional exploration. Correlated execution/outcome metrics are absent, so recommendation-to-score causality is unknown.
Evidence: 0f39916bcead4c199d1496208535c440, 733b4327fc224eeb8e563c6a6d2b1c6c, 43df77f6090a4f5a81612be73be10c3f, strategic_memory, health-step-246

#### OCR

No recognized instructions or failure messages are recorded in OCR metrics. The supplied game context provides the key instructions: arrow keys move one grid step, every move including wall bumps costs battery, and R restarts after battery depletion. No observed run-time message establishes that the terminal prompt appeared.
Evidence: game_context, gameplay_failure_metrics

#### Memory

Useful retained strategic memory includes the score formula, battery cost, resource types, and the need to descend. However, later findings repeatedly restate resource locations and low-battery advice rather than showing a persistent, verified map/path or updating plans based on measured outcomes. Claims about specific nearby items and coordinates remain strategic interpretations, not confirmed pickups.
Evidence: 0f39916bcead4c199d1496208535c440, 733b4327fc224eeb8e563c6a6d2b1c6c, 43df77f6090a4f5a81612be73be10c3f, 29ef99b46e134fada92a37f2674f2fcd

#### Prioritized recommendations

1. Replace blind repeated-direction exploration with a closed-loop, one-step policy: detect player and nearby targets, plan a short path to a battery/flower or stairs, then re-observe before spending more battery. Stop or replan when the expected target/state change is not confirmed. (evidence: game_context, input_activity, gameplay_outcome_metrics, gga-1:blarglike:728, gga-1:blarglike:1992)
2. Make the strategic layer prioritize survival and score explicitly: route to reachable batteries when battery is low, collect flowers only when affordable, and descend rather than continue broad exploration. Require current-state evidence and concise actionable directions in each response. (evidence: strategic_memory, 43df77f6090a4f5a81612be73be10c3f, 182592ae2bf94f8abf865c9194d3f71b, health-step-246)
3. Fix and regression-test the 8 rejected directional script variants; keep scripts to single cardinal steps unless the game confirms sequential execution semantics. Avoid simultaneous directional keys, which may not mean a diagonal move in this grid game. (evidence: script_execution, script_changes, cpu-keys-5bd2143e7c80)
4. Add outcome instrumentation linking each confirmed input to player position, battery/nutrient/floor changes and before/after screenshots; current outcome coverage is zero despite 50 eligible executions, preventing reliable effective/ineffective classification. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, executions)
5. Reduce startup latency and monitor the terminal prompt; if battery reaches zero, press R and verify a fresh run. No restart occurred in this episode, so recovery effectiveness is untested. (evidence: b4151de22505484f8a25adb471a4fb12, game_context, start_restart_metrics)

### cavebots

**Status:** complete

#### Gameplay

Very poor strategic progress: the run ends at raw 99/600 (0.165 normalized), with repeated digging attempts but no confirmed resource collection or defensive/economic build. The screenshots show the Core still at the cave/forest boundary while mutants are visible in the forest; pixel changes alone do not establish action success. Outcome attribution is unavailable (0 assessed executions).
Evidence: gga-1:cavebots:1988, gga-1:cavebots:1708, gga-1:cavebots:4, gga-1:cavebots:1228

#### Recovery

No start or restart was recorded (0 counts); effectiveness cannot be assessed. The run did not visibly reach a recovery/restart cycle, and whether one was needed or available is uncertain.
Evidence: gga-1:cavebots:4

#### Execution

Trace confirms 83 completed steps and one unverified step, but 11 scripts failed validation and 0 execution failures were recorded. Repeated clicks/digs and repeated right-scrolling consumed substantial activity; many actions target nearby coordinates without checking the result. The trace does not reliably classify individual actions as effective or ineffective; game-state success is unmeasured.
Evidence: gga-1:cavebots:4, gga-1:cavebots:340, gga-1:cavebots:584

#### Strategic LLM

12 requests produced 11 responses, with mean latency 8.15 s (p95 9.36 s); one was unanswered. Recommendations often repeated digging at the boundary despite evidence of “can't dig here,” “Unreachable block,” and an indestructible outer block. Some later suggestions to build generators/turrets/factory fit the stated objective, but executions and contribution are unverified; no correlated recommendation-to-outcome measurements exist.
Evidence: gga-1:cavebots:340, gga-1:cavebots:584, gga-1:cavebots:944, gga-1:cavebots:1228

#### OCR

No OCR metrics or recognized failure messages were recorded, despite screenshots visibly showing “Error: can't dig here,” “Unreachable block,” and “Outer block (indestructible).” Treat these as screenshot-observed instructions/errors, not trace-classified OCR findings.
Evidence: gga-1:cavebots:340, gga-1:cavebots:584

#### Memory

Strategic memory retained useful controls, objective, resource state, and the indestructible-boundary diagnosis. It was not consistently applied: subsequent recommendations continued to target the boundary and repeated dig locations. Retention is evidenced; causal usefulness is uncertain.
Evidence: gga-1:cavebots:584, gga-1:cavebots:1228

#### Prioritized recommendations

1. After each dig, inspect the resulting state and stop repeating the coordinate when the game reports unreachable/indestructible; choose an adjacent diggable tile based on current visual context. (evidence: gga-1:cavebots:340, gga-1:cavebots:584)
2. Use a validated early-game sequence to obtain resources and establish generator/turret/factory defenses before mutants advance; verify each build and resource change before continuing. Exact successful build placement remains uncertain from this run. (evidence: gga-1:cavebots:4, gga-1:cavebots:1708, gga-1:cavebots:1988)
3. Reduce strategic latency and avoid stale/redundant recommendations: request fresh state after meaningful actions, incorporate prior failures, and prefer short adaptive steps over long batches. (evidence: gga-1:cavebots:340, gga-1:cavebots:584)
4. Improve observability by capturing OCR/failure messages and before/after score, resource, and health values so action effectiveness and restart outcomes can be assessed reliably. (evidence: gga-1:cavebots:1988)

### off_line

**Status:** complete

#### Gameplay

Score tops out at raw 46 (normalized 0.0589) during repeated short runs, then the final run ends at raw 41. The score trace repeatedly resets to low values (e.g., 43 to 5, 46 to 3/5/4), consistent with repeated deaths/restarts; exact causes are not established. Long periods of idle input dominate the trace, while only a few steering bursts are evidenced. Outcome attribution is unavailable, so specific actions cannot be labeled effective or ineffective with confidence.
Evidence: gga-1:off_line:572, gga-1:off_line:800, gga-1:off_line:1096, gga-1:off_line:1516, gga-1:off_line:1892, stop-final

#### Recovery

One start and eight restarts were all confirmed. Initial start averaged 17.08 s; restarts averaged 3.64 s (0.25–6.71 s), so recovery did occur but the initial startup was slow and some restarts consumed substantial time. Space is the stated start/restart control. No evidence establishes whether alternative restart inputs would be faster.
Evidence: gga-1:off_line:4, 891b9b35e8ed43fb8f82d67fb2cdeb9d, 74a2b6b077464737aeee2ef6d0a6a3db, 5c4e74b5f9ad4d56a0cac2ec5372e227

#### Execution

Execution reliability was high: 154 completed, confirmed steps, no validation or execution failures, and one unverified step. Repeated patterns include 88 idle chunks across most of the run and short ArrowUp or ArrowRight+ArrowUp bursts; five ArrowDown+ArrowLeft actions also occurred. The trace lacks action-correlated score/health/resource measurements and assessed outcomes, so their gameplay effectiveness is unknown. Idle is not demonstrably beneficial merely because score sometimes rose during no-input intervals.
Evidence: cpu-idle-a77f8b3e4821, cpu-keys-5dd4a69d33b5, cpu-keys-5bd2143e7c80, cpu-keys-63779fc5954c

#### Strategic LLM

The 14 requests yielded 12 responses, with no reported failures/timeouts; mean latency was 1.76 s and p95 3.27 s. Recommendations repeatedly favored idle and small left/right corrections based on a claimed centered position, but the source screenshots were unavailable for correlated recommendation executions and no outcome attribution exists. Thus strategic quality and score contribution are uncertain; recommendations appear weakly grounded for the many subsequent idle actions.
Evidence: f350954274c64932a0debae4da5c9a24, 51426196ad40472eb78f4355f3038571, gga-1:off_line:1168

#### OCR

No OCR-recognized failure messages or failure-message records were supplied. Screenshots show the game instructions: stay on the green line, collect blue healing squares, avoid orange squares; no failure text is visible in the provided representative frames. Whether particular deaths were caused by hazards or leaving the line is unknown.
Evidence: gga-1:off_line:4, gga-1:off_line:1516, gga-1:off_line:1980

#### Memory

Strategic memory retained useful mechanics (green-line scoring, blue healing, orange hazards) and the suggested stay-centered/idle strategy. However, the retained position assessment may be stale: later screenshots show changing hazards, while recommendations reused earlier findings and lacked available source screenshots for execution correlation. No evidence shows memory improved score.
Evidence: f350954274c64932a0debae4da5c9a24, 9d585859a3064dc784b5666760315033, 51426196ad40472eb78f4355f3038571, gga-1:off_line:1516

#### Prioritized recommendations

1. Replace long open-loop idle periods with frequent visual checks and short corrective steering; explicitly re-evaluate hazards and line alignment before committing to another idle interval. Validate the policy against survival time and score over repeated runs. (evidence: gga-1:off_line:1516, gga-1:off_line:1892, gga-1:off_line:1980)
2. Improve startup/restart handling: minimize the 17.08 s initial delay and reduce restart delay variance (up to 6.71 s), while confirming the game has entered active play before resuming steering. (evidence: 891b9b35e8ed43fb8f82d67fb2cdeb9d, 5c4e74b5f9ad4d56a0cac2ec5372e227)
3. Make strategic recommendations depend on a current, available screenshot and recent execution outcomes; expire stale position/hazard claims instead of repeatedly recommending idle from an old frame. (evidence: f350954274c64932a0debae4da5c9a24, 51426196ad40472eb78f4355f3038571)
4. Add action-correlated score/health measurement and outcome review so steering patterns can be tested rather than inferred from score changes alone. (evidence: gga-1:off_line:352, gga-1:off_line:572, gga-1:off_line:1892)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is the largest cross-game limitation: all four runs report zero per-action pixel/score/health/resource changes, so physical execution cannot be tied to gameplay effects. Add aligned before/after state capture and outcome attribution (asteroid_capitalist, blarglike, cavebots, off_line).
- Strategic advice is not reliably correlated with execution; each game has no recommendation-to-outcome measurements, and each has at least one unanswered request except off_line. Enforce current-state grounding, expire stale findings, and track whether advice was executed.
- Recovery/start confirmation is inconsistent: asteroid_capitalist has an unconfirmed start and unverified Play click; cavebots records no lifecycle events; off_line confirms recovery but has slow startup and variable restart time. Standardize explicit active-play confirmation.

### Game-specific problems

- asteroid_capitalist — Score reached 310 by 53 s, then plateaued; later score readings returned to zero, consistent with a reset but not proving its cause. The run also had a 29.4 s no-input interval. Prioritize retargeting on plateau and verified recovery rather than more repeated blind fire. [health-step-256, health-step-316, health-step-321, stop-final]
- blarglike — Raw score ended at 2 (normalized 0.00111), with Floor 1 and battery down to 5. Eight script validations failed; broad repeated exploration did not produce meaningful progression. The evidence supports replacing it with short, verified target-directed routes, not attributing failure to a particular movement. [health-step-246, stop-final, script_execution]
- cavebots — Raw 99/600 (0.165 normalized), far below the objective; repeated digging continued despite visible unreachable/indestructible-block errors, while later building suggestions were not verified. Eleven scripts failed validation. [gga-1:cavebots:340, gga-1:cavebots:584, gga-1:cavebots:1708, gga-1:cavebots:1988]
- off_line — Repeated score resets (peak 46, final run 41) coincide with eight confirmed restarts; causality of individual deaths is unknown. 88 idle chunks dominate activity despite changing hazard context. Replace prolonged idle with checked, brief steering and hazard reassessment. [health-step-246, stop-final, cpu-idle-a77f8b3e4821, gga-1:off_line:1516]

### Transferable gameplay knowledge

- Prefer closed-loop control over long open-loop batches: verify state after a short action, then continue only if the intended progress/resource change is observed. This is especially score-relevant for blarglike and cavebots; per-action attribution remains unmeasured. [game_context, gga-1:blarglike:728, gga-1:cavebots:340]
- Treat explicit game feedback as a hard planning constraint: stop repeating a target reported unreachable or indestructible, and choose a newly verified alternative. [gga-1:cavebots:340, gga-1:cavebots:584]
- Use score plateaus and resource depletion as replanning triggers, not as proof of which preceding action failed. [health-step-256, health-step-316, health-step-246]
- For off_line, supplied instructions establish green-line scoring, blue healing squares, and orange hazards; keep alignment and reassess hazards before extended no-input periods. [gga-1:off_line:4, gga-1:off_line:1516]

### Script consolidation decisions

- Consolidate blarglike movement into validated single-cardinal-step primitives; retain multi-step routes only when each step is re-observed. Fix the eight rejected directional variants before relying on them; do not assume simultaneous direction keys produce useful diagonals. [script_execution, script_changes]
- Consolidate cavebots’ many coordinate-specific dig variants into a small parameterized, state-checked dig/build toolkit. Retire repeated boundary targets once an error is observed; validate build actions and resource prerequisites before registering a macro. [script_changes, gga-1:cavebots:340, gga-1:cavebots:584]
- Keep asteroid_capitalist firing/movement as short adaptive primitives rather than fixed repeated patterns, and add a verified menu-to-play recovery macro. Current execution confirmation proves input delivery, not tactical value. [step_status_counts, 2a4f9285ea23423197fcb08400d79a36]
- Keep off_line’s reliable basic steering/restart inputs, but do not encode long idle as a default policy; use bounded idle segments only when a fresh observation confirms safety. [cpu-idle-a77f8b3e4821, 891b9b35e8ed43fb8f82d67fb2cdeb9d]

### Prioritized recommendations

- P1 — Add per-action state/outcome instrumentation and use it to tune policies. Deterministic reports show zero outcome-change coverage across all four games, so this is the key prerequisite to separating poor strategy from ineffective inputs. [gameplay_outcome_metrics, objective_indicator_metrics]
- P2 — Replace open-loop repetition with short observe-act-verify loops; use plateau, resource depletion, or explicit error feedback to trigger replanning. Highest immediate targets: cavebots boundary digging, blarglike battery-limited exploration, and off_line long idle. [gga-1:cavebots:340, gga-1:blarglike:1992, gga-1:off_line:1516]
- P3 — Prioritize game-specific progression: asteroid_capitalist retarget after score plateaus and verify restart; blarglike seek affordable resources then descend; cavebots establish resource production/defense after verified digging; off_line preserve line alignment while avoiding hazards. [health-step-316, gga-1:blarglike:1992, gga-1:cavebots:1708, gga-1:off_line:4]
- P4 — Repair script validation and prune brittle duplicates: fix blarglike’s 8 and cavebots’ 11 validation failures, then retain only validated primitives or evidence-backed macros. [script_execution, script_changes]
- P5 — Reduce strategic waste: require fresh visual/state evidence for spatial claims, incorporate prior errors, and make requests concise/actionable. Lower latency alone is unlikely to improve score without execution/outcome linkage. [strategic_llm, recommendation_freshness_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v339-20261223_000254-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v339-20261223_000254-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 49 change(s) across Battery: 5 increased and 44 decreased; maximum values changed in 0 reading(s); 49 change(s) overlap verified script executions. Progress attribution: 0 passive, 48 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 94.1 words across 14 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v339-20261223_000254-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 8 change(s) overlap verified script executions. Progress attribution: 1 passive, 5 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 94.5 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v339-20261223_000254-gcastarter_r01_04_off_line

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

- Average findings length: 84.3 words across 3 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 14.52s | N/A | 14.52s | 1 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 17.08s | 3.64s | 5.13s | 9 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0300 | 10.1711 | 10.1711 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0388 | 10.4355 | 10.4355 | 15 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0365 | 10.3911 | 10.3911 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 11.6232 | 17.5654 | 17.5654 | 12 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
