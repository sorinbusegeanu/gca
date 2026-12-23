# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score rose from $0 to a $380 peak by 66.4 s, then the game returned to its menu by 73.2 s; the 100 s terminal raw score is reported as $0 while normalized score remains 0.06597. This suggests a death/reset or score-state transition, but the exact cause is uncertain. Score growth was intermittent, with long plateaus (notably $360 from 53–65.2 s); the menu screenshot shows Play available and the run later resumed, but ends amid a dense enemy field with no observed additional score. The trace has no assessed effective/ineffective action outcomes, so individual control patterns cannot be reliably ranked. [Evidence: score progression, screenshots, outcome metrics]
Evidence: health-step-66, health-step-321, health-step-316, health-step-366, gga-1:asteroid_capitalist:1464, gga-1:asteroid_capitalist:1976, gga-1:asteroid_capitalist:1988, gameplay_outcome_metrics

#### Recovery

The initial start was physically confirmed and started at 1.2 s; a later Play click is visible in the action trace at about 73 s after the menu appeared at 73.2 s, and gameplay resumed by 79.2 s (score reset to zero). Start/restart metrics report one started opportunity but zero confirmed starts, so confirmation accounting is inconsistent with the execution trace. Restart worked, but the restarted segment produced no recorded score increase through 100 s. [Evidence: start metrics, execution, score progression, screenshots]
Evidence: start_restart_metrics, 6436e47772094c618b175f677371e62c, start-click-play-f48f9eca9123, health-step-341, health-step-366, health-step-371, gga-1:asteroid_capitalist:1464, gga-1:asteroid_capitalist:1976

#### Execution

Input delivery was generally reliable: 183 completed steps, zero validation or execution failures, and 99.46% physical-execution coverage. One late click remained pending/unverified. Inputs repeatedly combined movement keys and firing, and some stretches used firing alone; score increased during parts of this play, but the sparse correlation and zero outcome assessments do not establish which pattern caused gains. [Evidence: execution metrics, representative executions, progression]
Evidence: script_execution, input_activity, 2cb56ecbe5e1469d83e2463b5e5be06a, 995b3c3d14a549d7818363c7aad648ce, 56a8bd63fb324b008b3aa351e7b0da6c, health-step-321

#### Strategic LLM

There were 12 strategic requests, 11 responses, and one unanswered request; no failed, timed-out, or invalid responses. Mean response latency was 4.30 s (p95 4.76 s). No strategic recommendations or correlated executions were supplied, so recommendation quality or contribution to score cannot be judged. [Evidence: strategic metrics, strategic requests, recommendation freshness]
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. The supplied menu screenshot explicitly shows the Play control and movement/aim instructions; gameplay text states firing is by mouse, but there is no evidence of a specific failure message. [Evidence: screenshot, game context, failure metrics]
Evidence: gga-1:asteroid_capitalist:4, game_context, gameplay_failure_metrics

#### Memory

No strategic memory entries were supplied, so usefulness, retention, or reuse of memory is unknown. [Evidence: strategic memory]
Evidence: strategic_memory

#### Prioritized recommendations

1. Improve restart recovery: detect the returned menu promptly, click Play, verify active gameplay, then immediately resume a deliberate score-seeking policy; ensure post-restart score tracking is not confused with the previous run’s peak. (evidence: gga-1:asteroid_capitalist:1464, start_restart_metrics, health-step-366, health-step-371, gga-1:asteroid_capitalist:1976)
2. Replace extended unguided action repetition with short, visually checked aim-and-fire intervals; target visible rival ships and retain movement for survival. Measure score/health before and after each interval before labeling any pattern effective. (evidence: input_activity, game_context, gga-1:asteroid_capitalist:612, gga-1:asteroid_capitalist:1000, gameplay_outcome_metrics)
3. Use a faster strategic-response path or act while waiting, and reconcile the one unanswered request; current strategic latency and absent recommendation-execution links make strategic value unverified. (evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics)
4. Add failure/state OCR and per-action score/health attribution so menu transitions, lives, and action effectiveness can be diagnosed instead of inferred from screenshots alone. (evidence: gameplay_failure_metrics, current_state_metrics, gameplay_outcome_metrics, objective_indicator_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score finished at 2 (normalized 0.0011): it reached 1, briefly fell to 0, then reached 2 and stayed there. The agent remained on Floor 1 and did not reach the stairs; battery steadily depleted. Repeated movement and idling consumed turns without sustained score progress. Outcome attribution is not available: 0/97 eligible executions assessed, and correlated score/resource deltas are absent. Screenshots show the player changing position, but pixel changes alone do not establish action effectiveness.
Evidence: gga-1:blarglike:4, gga-1:blarglike:144, gga-1:blarglike:276, gga-1:blarglike:420, gga-1:blarglike:1992

#### Recovery

One start was confirmed, but took 45.38 seconds; no restart was recorded. A later `r` input was physically executed, but the trace does not establish that it restarted the game. The run did not recover into a new episode or improve past score 2.
Evidence: cf6b254eb0384525a4f3a61c1db74ba7, 81c9d6c000344fe4a9c002bb03b4937e

#### Execution

118 script steps completed and one was unverified; there were no execution failures, but four directional exploration proposals were rejected. One-step movement and multi-step `explore_right`/`explore_down` were physically executed; repeated rightward exploration and idle periods are documented, but effectiveness is not labeled. The `collect_battery_near` plan was repeated while battery fell from 26 to 11 in later findings, so collection success is unconfirmed. Avoid simultaneous directional keys and confirm outcomes after each move; the trace does not prove those combinations caused failure.
Evidence: gga-1:blarglike:blarglike, 417935312b8d4e718f5df65cbd397023, 285dd06d4b224c00a8b9e161877eca07, 95e6a116656e4a37948db83e6e6fa5d1, gga-1:blarglike:4

#### Strategic LLM

All 16 requests returned valid responses with no failures, but mean latency was 6.34 s (p95 9.76 s). Advice correctly identified score mechanics, battery cost, collectibles, and stairs, yet execution did not reliably follow a current route: recommendations repeated exploration or battery collection, and some requests used stale source observations. Strategic contribution to score is uncertain; no outcome-correlated recommendation metrics were available.
Evidence: 9868f97b472c4fdaba6c2e5a95b2e37a, c44cb157ad6c4736bc93f15541ca4667, c82f8dea8fdc44faad09afd41df2f7c1, 340ca78d564b4f70b3f95167bd92a676

#### OCR

No OCR text regions, recognized failure messages, or failure-message counts were recorded. The game instructions specify that battery reaching zero displays a mission-success/restart prompt, but this trace does not establish that prompt appeared; the final screenshot still shows active gameplay.
Evidence: gga-1:blarglike:1992

#### Memory

Strategic findings retained useful mechanics and later state estimates (floor, nutrients, battery, items, stairs), but some spatial/item interpretations vary between responses and are explicitly uncertain (for example, flowers described as butterflies or green dots). Repeated advice to collect batteries and nutrients then descend was not converted into a verified, time-bounded route; retention quality is therefore mixed.
Evidence: 9868f97b472c4fdaba6c2e5a95b2e37a, c82f8dea8fdc44faad09afd41df2f7c1, 340ca78d564b4f70b3f95167bd92a676, a92701883c7a4d05825bd5895ead3329

#### Prioritized recommendations

1. Use short, single-direction steps with a fresh screenshot/state check after each; stop repeating a direction when position or resource state fails to confirm progress. Avoid idle waits and minimize wall bumps, since every move costs battery. (evidence: gga-1:blarglike:4, gga-1:blarglike:144, gga-1:blarglike:276)
2. Plan a concrete route to the nearest nutrient and stairs, collecting batteries only when reachable without jeopardizing descent; prioritize descending before battery depletion rather than open-ended exploration. (evidence: gga-1:blarglike:604, gga-1:blarglike:1240, gga-1:blarglike:1992)
3. Reduce strategic latency and refresh recommendations from the latest observation before execution; discard stale scripts and require outcome checks before replaying a multi-step collection plan. (evidence: 9868f97b472c4fdaba6c2e5a95b2e37a, 340ca78d564b4f70b3f95167bd92a676, 95e6a116656e4a37948db83e6e6fa5d1)
4. Correct or validate directional script proposals and retain only executable controls; four exploration scripts were rejected, limiting available navigation options. (evidence: 417935312b8d4e718f5df65cbd397023)

### cavebots

**Status:** complete

#### Gameplay

Very low progress: raw score 99/600 (normalized 0.165), with no evidenced battle start or base destruction. Energy rose 20→29 while Iron and Stone remained 0; the Core was moved toward the east, but the run largely repeated digs against blocks reported unreachable or indestructible. Action outcomes are not formally classified, so pixel changes should not be treated as proof of success. Some screenshot-correlated actions coincide with Energy increases, but these may be passive regeneration. [gga-1:cavebots:4, gga-1:cavebots:320, gga-1:cavebots:1972]
Evidence: gga-1:cavebots:4, gga-1:cavebots:320, gga-1:cavebots:548, gga-1:cavebots:804, gga-1:cavebots:1112, gga-1:cavebots:1176, gga-1:cavebots:1688, gga-1:cavebots:1972, stop-final

#### Recovery

Start/restart effectiveness is unknown: metrics record 0 starts, 0 restarts, and no confirmations or opportunities. PLAY/OK clicks were attempted, but their success is unverified; the trace does not establish a battle start or reset. [ed5f9af56c374c96834dc583ab425841, 331ac64cf2cb45518c3e0a8d00983915, 5b81b909ffee47b98c57ad2982a7e9a4, e6dd5496f28349d2b571a075a3c3fb16]
Evidence: ed5f9af56c374c96834dc583ab425841, 331ac64cf2cb45518c3e0a8d00983915, 5b81b909ffee47b98c57ad2982a7e9a4, e6dd5496f28349d2b571a075a3c3fb16

#### Execution

85 steps completed and 1 was unverified; no execution failures, but 13 proposed scripts were rejected at validation. Confirmed inputs include repeated digging, right-click Core moves, scrolling, and late build-key presses; effectiveness is unassessed (0/70 executions assessed, no pixel/score/resource outcome coverage). Repeated left-click patterns ran for long stretches without result checks. Digging while the cursor was over an 'Unreachable block' or 'Outer block (indestructible)' is an evidenced ineffective pattern; repeated right-click movement and build attempts cannot be judged successful from input completion alone. [gga-1:cavebots:320, gga-1:cavebots:1176, 200efe04a86647de960190dcc83e796e, 1f103c9deb524ed4902950532782685b, 1ea136a4e4ba49f9a1574d437aaa22a1]
Evidence: gga-1:cavebots:320, gga-1:cavebots:1176, gga-1:cavebots:1688, 200efe04a86647de960190dcc83e796e, 1f103c9deb524ed4902950532782685b, 1ea136a4e4ba49f9a1574d437aaa22a1

#### Strategic LLM

12 requests produced 11 responses (1 unanswered), averaging 8.17 s latency. Advice correctly noted adjacency for digging and the objective’s need for resources/buildings, but contribution appears poor: recommendations were stale relative to execution, repeated digging continued despite zero Iron/Stone and observed unreachable/indestructible blockers, and building advice arrived late without verified placement. No request-to-execution outcome attribution is available, so exact contribution remains uncertain. [850b53389fb44f9885c4a5f81b351465, a0022f60d7154ecba167686c21c5c196, 4dfdae57291b4048b36d63a811373ace, 1582a7cdd06146c48a44d24b2aff8e00]
Evidence: 850b53389fb44f9885c4a5f81b351465, a0022f60d7154ecba167686c21c5c196, 4dfdae57291b4048b36d63a811373ace, 1582a7cdd06146c48a44d24b2aff8e00

#### OCR

No OCR-recognized failure messages were recorded in metrics. Screenshots nevertheless visibly show 'Unreachable block', 'Outer block (indestructible)', and 'Error: can't dig here', which are important feedback to stop repeating those targets. [gga-1:cavebots:320, gga-1:cavebots:1176, gga-1:cavebots:1688]
Evidence: gga-1:cavebots:320, gga-1:cavebots:1176, gga-1:cavebots:1688

#### Memory

Strategic findings were retained across requests: adjacency matters, Energy regenerates, and Iron/Stone were still 0; later findings also captured the indestructible boundary. However, memory did not reliably prevent stale or repeated actions, and claims that resources were available or that relocation would advance/reset play were hypotheses, not established outcomes. [850b53389fb44f9885c4a5f81b351465, a0022f60d7154ecba167686c21c5c196, 02f8bcc6b4b9470181e69665a36ca588, 796117dd3c36408cafedb23831096350]
Evidence: 850b53389fb44f9885c4a5f81b351465, a0022f60d7154ecba167686c21c5c196, 02f8bcc6b4b9470181e69665a36ca588, 796117dd3c36408cafedb23831096350

#### Prioritized recommendations

1. Add a closed-loop dig policy: target only a currently visible block adjacent to open tunnel; after each small dig batch, check the tooltip and resource counters, then change target immediately on unreachable/indestructible feedback. Avoid fixed coordinate batches based on old screenshots. (evidence: gga-1:cavebots:320, gga-1:cavebots:1176, gga-1:cavebots:1688, 4dfdae57291b4048b36d63a811373ace)
2. Prioritize collecting Iron/Stone before issuing build keys; verify resource changes and building placement after each attempt. Do not infer a successful generator, turret, or factory from key execution alone. (evidence: gga-1:cavebots:1972, 1ea136a4e4ba49f9a1574d437aaa22a1, 85d2a3ff676b40ab90a5e51ba25b563a, 3a00a84e5f4e41d49be481c2e42e899f)
3. Verify lifecycle state before clicking PLAY/OK or attempting restart: detect the visible button/state, issue one click, and confirm a battle clock/state transition before proceeding. Current start/restart counts are zero despite repeated clicks. (evidence: ed5f9af56c374c96834dc583ab425841, 331ac64cf2cb45518c3e0a8d00983915, e6dd5496f28349d2b571a075a3c3fb16)
4. Reduce strategic latency and refresh spatial grounding before execution; discard stale coordinates and avoid generating many speculative scripts from one old frame. Confirm only actions with observable game-state evidence. (evidence: 850b53389fb44f9885c4a5f81b351465, 0300b147a0064d80b56c02aa4a11c409, 1582a7cdd06146c48c57ad2982a7e9a4)

### off_line

**Status:** complete

#### Gameplay

Very low normalized score (0.0589). Repeated resets cap runs around 46; long stretches of idle input are interspersed with short steering bursts. The game instructions say score is time on the green line, with blue pickups healing and orange hazards draining health. Exact action effectiveness is unmeasured: no execution has correlated score, health, resource, or pixel-change outcomes, so steering effects cannot be attributed confidently.
Evidence: gga-1:off_line:4, gga-1:off_line:364, gga-1:off_line:992, gga-1:off_line:1992

#### Recovery

Start and all 7 restarts were confirmed, but start took 17.68 s and restarts averaged 3.30 s (range 1.45–6.34 s). Each restart appears to begin another short run; score traces repeatedly return to low values after reaching 43–46. Recovery succeeded operationally, but was not score-effective overall.
Evidence: gga-1:off_line:4, gga-1:off_line:992, gga-1:off_line:1908

#### Execution

No validation or script-execution failures; 169 steps completed and one final idle step is unverified. Many confirmed actions were idle (99 repeated idle candidates); repeated up/left steering and down-left bursts also occurred. Runs reached score 46 after early steering and idle periods, but the trace has no causal outcome measurements, so these patterns cannot be labeled effective or ineffective individually. Long idle periods while gameplay was active are a clear opportunity cost, not proof of specific damage.
Evidence: gga-1:off_line:1992, gga-1:off_line:364, gga-1:off_line:600

#### Strategic LLM

15 requests, 9 responses, no reported errors; two findings. Recommendations were generic (stay centered, avoid orange, collect blue) and relied on a stale source view (score 4 at 18.4 s) with no source screenshot available. Several recommended scripts were idle, and the same response was reused across multiple later selections. Contribution to score is unknown; no recommendation-to-outcome correlations were recorded.
Evidence: gga-1:off_line:364, gga-1:off_line:600

#### OCR

No OCR-recognized or detected failure messages, and no current-state failure records. Screenshots show title/restart screens with score/highscore 46 and active play later; the repeated run resets are consistent with deaths or game-over, but the exact failure message and cause are unknown.
Evidence: gga-1:off_line:992, gga-1:off_line:1908, gga-1:off_line:1992

#### Memory

Strategic memory retained useful controls, objective, hazard/pickup meanings, and a general centering strategy. However, its initial position/score summary was stale by the later response, and it did not preserve verified action-outcome learning. No registered or generated scripts were added.
Evidence: gga-1:off_line:364, gga-1:off_line:1992

#### Prioritized recommendations

1. Replace long idle windows with frequent state checks and short, feedback-driven steering corrections to remain on the green line; validate each action against subsequent score/health observations rather than assuming visual motion indicates success. (evidence: gga-1:off_line:364, gga-1:off_line:600, gga-1:off_line:1992)
2. Improve lifecycle handling: recognize game-over promptly and restart with minimal delay, then immediately resume active steering. The initial start delay and repeated multi-second restart delays waste a substantial share of the 100-second episode. (evidence: gga-1:off_line:4, gga-1:off_line:992, gga-1:off_line:1908)
3. Refresh strategic context with current screenshots/state before recommending actions; avoid reusing stale advice and idle scripts when active steering is needed. (evidence: gga-1:off_line:364, gga-1:off_line:600)
4. Add outcome instrumentation linking executed inputs to score and health changes. Current metrics cannot establish which steering direction or hazard-avoidance pattern improves score, limiting confidence in tactical changes. (evidence: gga-1:off_line:1992, gga-1:off_line:364)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is effectively absent across all four games: pixel/score/health/resource change coverage is 0%, with no execution-to-outcome correlations. Physical delivery is mostly reliable, so the primary harness gap is verifying game-state effects, not sending inputs.
- Lifecycle telemetry is inconsistent or incomplete: Asteroid Capitalist shows a physically executed restart but zero confirmed starts; Cavebots records no lifecycle opportunities despite attempted start clicks; Off Line confirms recoveries but spends substantial time starting/restarting.
- Strategic advice is slow or stale relative to gameplay (about 4.3–8.2 s mean latency where measured), with unanswered requests in Asteroid Capitalist and Cavebots; action selection is not reliably tied to fresh observations.
- Failure/state feedback is under-captured: OCR/failure-message metrics are zero even where Cavebots screenshots contain explicit dig errors, preventing the harness from converting feedback into action stops.

### Game-specific problems

- Asteroid Capitalist: modest score gain (peak 380; normalized 0.066) followed by a menu transition and no recorded post-restart gains. The cause of the reset is uncertain; the run also has long score plateaus and no evidence identifying effective firing/movement patterns.
- Blarglike: score 2 (normalized 0.0011), remained on Floor 1, and battery depleted. Repeated exploration, idling, and an unverified battery-collection route did not produce confirmed progress toward stairs.
- Cavebots: score 99/600 (normalized 0.165), with Iron and Stone still 0 and no evidenced battle start/base destruction. Repeated digging targeted unreachable or indestructible blocks; 13 proposed scripts failed validation.
- Off Line: normalized score 0.0589; repeated short runs capped around 46 amid long idle stretches. Start/restarts were confirmed, but latency and repeated resets consumed play time; steering efficacy remains unmeasured.

### Transferable gameplay knowledge

- Use short action batches followed by fresh state checks; execution confirmation alone does not prove progress, and repeated actions should stop when objective/resource state fails to change.
- Treat explicit game feedback as a policy constraint: stop digging on unreachable/indestructible targets; avoid continuing a route when battery/resource counters show no benefit.
- Prioritize each game's score loop rather than generic movement: descend toward stairs while managing battery in Blarglike; acquire required materials before building in Cavebots; actively steer to remain on Off Line's scoring line; maintain aim-and-fire while surviving in Asteroid Capitalist.
- Recovery should be state-aware: detect menu/game-over, perform the minimum start/restart action, verify active play, then immediately resume the score-seeking policy. Do not assume a click or key restarted the game.

### Script consolidation decisions

- Keep shared primitive controls (single-direction movement, idle, click/fire) as parameterized actions; avoid proliferating one-off coordinate- or duration-specific scripts.
- For Blarglike, retain a small set of validated directional steps and replace fixed multi-step exploration/collection macros with feedback-driven navigation; reject or repair the four invalid exploration proposals.
- For Cavebots, consolidate dozens of near-duplicate dig-coordinate scripts into a grounded dig primitive with current-frame target, adjacency/tooltip checks, and resource verification. Preserve distinct build and Core-move actions only after validating prerequisites and effects.
- For Off Line, remove idle as a default strategic action and make steering corrections short and state-conditioned; keep restart separate from ordinary steering.
- For Asteroid Capitalist, consolidate repeated fire-key and movement-plus-fire variants into a small set of tactical controls with adjustable aim point and duration; require post-batch score/health checks before promoting a pattern.

### Prioritized recommendations

- P1 — Add closed-loop outcome capture across games: associate each input batch with before/after score, health/resources, and lifecycle state; record OCR/tooltips and expose effective/ineffective results. Current zero outcome coverage blocks reliable tactical optimization.
- P2 — Prioritize game-specific score loops: Cavebots should dig only reachable adjacent blocks and secure materials before builds; Blarglike should route to stairs while budgeting battery; Off Line should replace idle windows with active line-following; Asteroid Capitalist should resume deliberate combat immediately after menu recovery.
- P3 — Make lifecycle recovery prompt and verified. Detect menu/game-over, issue one start/restart, confirm gameplay, and avoid spending repeated actions in inactive states; this is especially important for Asteroid Capitalist and Off Line.
- P4 — Refresh strategic grounding and reduce wait cost: base recommendations on the latest screenshot/state, discard stale scripts, and let safe short actions proceed while slow responses are pending.
- P5 — Consolidate scripts and harden validation: parameterize directional/fire/dig primitives, remove near-duplicate macros, and gate resource/build actions on prerequisites. Re-run short tests to verify both execution and score-relevant state changes.

## Deterministic evidence and metrics

## asteroid_capitalist — v3310-20261223_001800-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v3310-20261223_001800-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 44 change(s) across Battery: 3 increased and 40 decreased; maximum values changed in 1 reading(s); 44 change(s) overlap verified script executions. Progress attribution: 0 passive, 42 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 91.5 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3310-20261223_001800-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 5 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 95.7 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3310-20261223_001800-gcastarter_r01_04_off_line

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

- Average findings length: 70.5 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 45.38s | N/A | 45.38s | 1 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 17.68s | 3.30s | 5.10s | 8 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0312 | 10.2323 | 10.2323 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0390 | 10.3743 | 10.3743 | 14 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.2372 | 10.4986 | 10.4986 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 12.0761 | 17.7753 | 17.7753 | 13 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
