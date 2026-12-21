# Gameplay post-mortem analysis

## asteroid_capitalist — v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist

Duration: 303.12s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~13.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~27.4s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~261.9s, death_or_restart ~27.4s, start_screen ~13.6s.

### Detected problems

- **start_screen 0.2–13.8s (13.6s):** Initial title/instructions and Play screen before gameplay; a Play click was issued and subsequent sample shows active play.
  - Screenshots: [0.2s](../episodes/v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [13.8s](../episodes/v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000276.jpg); actions: left mouse ×3, a + left mouse, a.
  - Cause (confirmed): Play was clicked to begin the game..
- **death_or_restart 93.2–107.0s (13.8s):** The run ends and results screen reports $910. This lifecycle transition is consistent with game completion, not an input failure.
  - Screenshots: [93.2s](../episodes/v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001864.jpg), [107.0s](../episodes/v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002140.jpg); actions: left mouse ×2, w + left mouse ×2, a + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 286.2–299.8s (13.6s):** Results screen at $470 is followed by a new run at $20. The transition is a restart; intervening idle time is lifecycle/menu handling rather than input-free active gameplay.
  - Screenshots: [286.2s](../episodes/v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000005724.jpg), [299.8s](../episodes/v260-20261221_164512-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000005996.jpg); actions: ArrowLeft, left mouse ×2, d + left mouse ×2.
  - Cause (likely): not established.

### Visual summary

Reviewed 24 sampled screenshots show an initial title screen, three results/restart states (one directly reporting $910 and one $470), and successive active runs. Scores rose during active play, so long stretches of repeated fire/movement should not be labeled ineffective merely because some individual samples plateaued. No confirmed active-gameplay no-input problem is established: flagged gaps are short and coincide with sparse samples or lifecycle boundaries. Deterministic metrics: 29/29 strategic requests responded, mean latency 5.6351945402445915 s, p95 8.04436503292527 s, max 8.175542523968033 s; 19 validation failures, zero execution failures. Requested-vs-physical comparison: many verified steps requested 1500–2000 ms but actual holds were 200 ms, and steps marked pending/unconfirmed cannot be treated as confirmed physical feedback. Among supplied examples, start click 84742ec083144bc9803cdbf6fa94a76e was physically confirmed at requested 50 ms; no discrepancy count was reported in deterministic metrics (requested_executed_discrepancies is empty).

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 42ce13f09f8f4e028cb7349a290b21ba cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 73.8 words across 29 response(s).
- **Useful discoveries:** Repeated LMB-only clicks were followed by score remaining $0 at the first gameplay sample; later repeated sustained-fire/movement spans coincided with substantial score gains. The reviewed gameplay screenshots show enemy clusters on both sides, while the player is identifiable as a small colored ship and the white triangular marker is a separate aim/cursor indicator. Strategic evidence was mixed: some later score increases coincide with W or D plus fire, but these sampled screenshots do not establish which individual script caused each gain. Responses 2063020b5cda4e8d8a2feb0e4d83cd3a and later findings correctly noted score increases; response 0fc6a80146b04f43ad147b959935c504 correctly identified the $620 results/Play screen, but the subsequent response 5f4f654d4c2545ffa1a2efac526daf80 ignored the visible results screen and incorrectly continued the previous run narrative.
- **Redundant or stale information:** The recurring claim that the same right/up scripts are effective and that short clicks are less effective was repeated across many responses (for example 016a9ef397b84540a6beba856ab7962f, 10412426d4b44fda9d7e699af2e0b54e, and fb3f6c22dbf54a24bf7d9f6f44c24788) without clearly separating current-run score from prior-run totals. Statements that enemies were currently clustered top-right became stale when reviewed samples showed changing layouts and resets.
- **Incorrect observations:** Some responses over-attributed score gains to particular scripts despite multiple actions and sparse screenshots (e.g. 3e28db62ccb943dbbf05232891489d62 and 2063020b5cda4e8d8a2feb0e4d83cd3a). Response 5f4f654d4c2545ffa1a2efac526daf80 said the score remained $0 throughout a window despite the reviewed gameplay sample at 2140 showing $40; it also overlooked the previous results screen. Several findings describe the ship as near center-left/center when sampled ship positions vary; do not confuse the white aim marker with the ship. A title/restart screen after active play is results/restart, not a first-run start screen.
- **Useful knowledge retained across calls:** The basic controls from the initial screen (WASD/arrows move, mouse aim/fire) were retained in subsequent findings. Later findings repeatedly retained the valid broad observation that sustained firing coincided with score increases, but did not reliably preserve run boundaries: the $910 run ending at 1864, later fresh $0 runs at 3156 and 4612, and the $470 results screen at 5724 should have reset score context. Across 29 findings averaging 73.75862068965517 words, the repeated tactical narrative was retained more consistently than lifecycle and evidence-confidence caveats.
- **Recommended improvements:** Maintain an explicit run ledger: each reviewed screenshot's score, lifecycle state, and run ID; reset score context only when a visible results screen or clearly new gameplay-at-zero appears. Treat unreviewed request screenshot IDs as unavailable evidence. Attribute a result to an individual action only with temporally adjacent visual change and confirmed physical feedback; otherwise say the action span coincides with progress. Compare requested action signatures against confirmed physical inputs: many requested long holds were actually 200 ms, and pending/unconfirmed steps are not proof of executed feedback. Before each response, re-check the current reviewed screenshots for title/results/restart state rather than carrying forward stale findings. Preserve deterministic latency and validation counts verbatim.

## blarglike — v260-20261221_164512-gcastarter_r01_02_blarglike

Duration: 398.88s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~1.4s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~393.7s across 1 interval(s).
- **Approximate state time:** active_gameplay ~397.3s, start_screen ~1.4s.

### Detected problems

- **start_screen 0.2–1.6s (1.4s):** The episode begins at the title screen; it remains visible after an ArrowRight press and a diagonal movement request. A later r press starts gameplay. The delay is bounded by the sampled screenshots.
  - Screenshots: [0.2s](../episodes/v260-20261221_164512-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [0.8s](../episodes/v260-20261221_164512-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000016.jpg), [1.6s](../episodes/v260-20261221_164512-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000032.jpg); actions: ArrowRight, ArrowDown+ArrowRight, idle.
  - Cause (unknown): not established.
- **no_input_active_gameplay 5.2–398.9s (393.7s):** Gameplay is visibly active at :104 and remains unchanged in subsequent samples through :5916: player stays in place, battery remains 50/50, nutrients 1, score 0, Floor 1. No confirmed physical input follows the early start/movement attempts. This is an input-free interval, not a menu or lifecycle screen; intent (including waiting) cannot be determined from the supplied evidence.
  - Screenshots: [5.2s](../episodes/v260-20261221_164512-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000104.jpg), [1.6s](../episodes/v260-20261221_164512-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000032.jpg), [0.8s](../episodes/v260-20261221_164512-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000016.jpg); actions: ArrowRight, ArrowDown+ArrowRight, idle, r.
  - Cause (unknown): not established.

### Visual summary

The title prompt persisted through the early ArrowRight and ArrowDown+ArrowRight actions; the confirmed r input was followed by active gameplay. Once active, the player remained visibly stationary with unchanged HUD and zero score through the final supplied screenshot. Deterministic metrics report 29 strategic requests and responses, mean latency 4.338768507177331 s, p95 5.412180982995778 s, max 7.2433454390848055 s, and one invalid response. Script validation failed 20 times; execution failures were zero. Requested versus confirmed physical-input discrepancies were zero. Only four physical-input observations are listed as verified steps; no continuing movement input is evidenced. The evaluator score samples are all zero.

### Strategic LLM Memory

- **Average findings length:** 82.6 words across 28 response(s).
- **Useful discoveries:** Responses repeatedly identified the same static Floor 1 state and nearby collectible/stairs hypotheses, while correctly retaining the basic movement/score objective. The supplied reviewed screenshots support static player position and HUD from gga-1:blarglike:104 onward. Strategic findings count is exactly 28, with average 82.60714285714286 words. The first response's claim that gameplay had already started is not supported by its listed request screenshots, which include the title prompt; active gameplay is visibly established only in the later reviewed screenshot gga-1:blarglike:32.
- **Redundant or stale information:** Many responses repeat the same battery, nutrients, floor, nearby-objective, and “no moves made” statements without new visible evidence (for example response_ids 12cc918d84e1469d8b6b64d5edea4843, 821f889409c3400e9b795b3801ea6c6b, and 4a733912ed084664b2bbd574a84c7a60). Repeated map/object locations become stale when carried forward without confirming movement or refreshing from the reviewed screenshots.
- **Incorrect observations:** The first response asserts the game started and player was on Floor 1 in the evidence window, although its request screenshot IDs are title-screen samples and no execution history was submitted (response_id 387b51d5ac1e460c831c38cafefd70ee). The repeated assertion that particular nearby flower/battery/stairs locations are confirmed is not visually verified by the listed reviewed screenshots for most response windows; several cited request IDs are not in reviewed_screenshot_ids. The repeated “no movement executed yet in evidence window” wording also fails to account for the executed early inputs, though those inputs did not produce a lasting visible change in sampled state.
- **Useful knowledge retained across calls:** The broad objective of collecting nutrients and reaching stairs, plus the stationary Floor 1 / score 0 state, recurs throughout the responses. However, there is no evidence that the requested movement scripts were executed: strategic_scripts_executed is empty in every response. The same plan was repeated without resolving the 20 validation failures or adapting the execution approach.
- **Recommended improvements:** Gate state claims on screenshots actually reviewed; explicitly mark unreviewed request screenshots as unverified. Separate confirmed facts (title prompt, HUD values, player position) from inferred mechanics and object locations. After a response proposes an action, check execution history and the next reviewed screenshot before describing it as done or repeating its plan. Track the deterministic 20 validation failures and simplify/revalidate scripts before resubmitting; avoid repeated stale recommendations when no scripts execute. Interpret the 393.68 s gameplay interval as input-free, but do not infer whether it was intentional waiting.

## cavebots — v260-20261221_164512-gcastarter_r01_03_cavebots

Duration: 316.09s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~17.1s across 1 interval(s).
- **Approximate state time:** active_gameplay ~315.9s.

### Detected problems

- **no_input_active_gameplay 299.0–316.1s (17.1s):** Trace marks a long input-free interval after the last sampled gameplay image. The last available screenshot still shows active gameplay, but there is no later screenshot to establish what happened during the interval. It may be intentional waiting; the deterministic score samples also stop increasing after 299.2 s, but that alone does not establish a gameplay cause.
  - Screenshots: [299.4s](../episodes/v260-20261221_164512-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000005988.jpg), [287.6s](../episodes/v260-20261221_164512-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000005752.jpg); actions: left mouse ×13, r ×6, ArrowLeft, w.
  - Cause (unknown): not established.

### Visual summary

All reviewed screenshots show active gameplay, not title, menu, death, or restart screens. Gameplay did make visible progress: the cave expanded, Stone increased from 0 to 18, Iron reached 16, and some actions produced explicit dig-complete feedback. Repeated clicking also targeted invalid or unreachable blocks. The deterministic trace reports 29/29 strategic responses, zero failures/timeouts/invalid responses, mean latency 4.784731396064483 s, p95 5.15377597999759 s, max 5.535183000960387 s; 7 script validation failures and zero execution failures. No requested-versus-confirmed physical-input discrepancies were reported; sampled click/key actions have confirmed physical feedback. The evaluator score samples rise from 0 to 299 by 299.2 s, then remain 299 at stop-final (300 s); treat these as supplied metrics, not proof of game-objective progress.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 69.1 words across 29 response(s).
- **Useful discoveries:** The supported mechanic that digging expands the cave and yields Stone is borne out by the screenshots: Stone rises from 0 at gga-1:cavebots:4 to 18 at gga-1:cavebots:5752. The build hint at gga-1:cavebots:816 gives Generator cost as 1 iron/6 stone. The fact that some targets fail is directly visible in errors at gga-1:cavebots:536, gga-1:cavebots:4484, and gga-1:cavebots:4728. These gameplay discoveries align with responses 93a0ba8b81d84b9b9689935551eee0d9 and 869bc550b258422c803ce3380ae75249, while the later images also show continuing resource accumulation.
- **Redundant or stale information:** Many responses repeat the same advice to dig adjacent to existing cave space and repeat the same 'can't dig here'/'Unreachable block' warning without reporting a new verified tactic. This pattern is especially apparent in responses 54952e507779481fa86e3f9f51d8ae5f through 96f15b550ea7495896cf47411c151bd4. The repeated assertion that a generator cannot be built due to zero iron becomes stale as later screenshots show Iron 2, 7, 10, 11, and 16 (gga-1:cavebots:4992 through gga-1:cavebots:5988); no supplied screenshot confirms a generator was ultimately built.
- **Incorrect observations:** Several claims exceed the supplied visual evidence. `All cpu-opener scripts failed` in response bfcfd82c9cfe4bb2a2f15b99a7e411f7 is not established by the supplied screenshots, and repeated clicks cannot be called resultless when visible resources or terrain change. The broad 'outer boundary indestructible' interpretation is partly supported by gga-1:cavebots:4728, but does not explain all failures: gga-1:cavebots:4484 explicitly says unreachable and gga-1:cavebots:4992 says can't dig here. Earlier claims of specific success attribution and resource changes at unreviewed request screenshots must remain unverified here; only the 24 listed screenshots were visually reviewed.
- **Useful knowledge retained across calls:** The core lesson that digging is spatially constrained persists across responses, from 93a0ba8b81d84b9b9689935551eee0d9 to 96f15b550ea7495896cf47411c151bd4. Later responses continue to mention adjacent targeting and invalid-target feedback. But the memory is not reliably updated with newly observed conditions: the zero-iron build limitation is repeated after iron visibly accumulates, and later findings continue to rely on prior generic failure descriptions rather than separating failed clicks from successful digging and passive resource collection.
- **Recommended improvements:** Require each response to separate directly observed facts from prior hypotheses, and to cite only screenshots actually included in its reviewed set. Track resource values and target/error changes as state deltas; invalidate resource constraints when counters change. For repeated actions, distinguish verified no-change intervals from mixed intervals where terrain, player position, lifecycle, or resources change. Do not attribute changes to a specific click without adjacent visual/action evidence. Require a fresh check of target reachability and distinguish 'can't dig here', 'unreachable', and indestructible feedback instead of collapsing them into one cause. Keep deterministic latency, validation, execution, and input-discrepancy metrics verbatim.

## off_line — v260-20261221_164512-gcastarter_r01_04_off_line

Duration: 300.32s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~15.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~54.0s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~230.3s, death_or_restart ~54.0s, start_screen ~15.8s.

### Detected problems

- **start_screen 0.2–16.0s (15.8s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [16.0s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000320.jpg); actions: Space ×2, ArrowDown+Space, ArrowLeft+ArrowUp, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 30.2–44.8s (14.6s):** The title/restart screen at 30.2s shows score 0 and high score 30 after active gameplay at 16s; this is a post-play lifecycle transition, not the initial title screen.
  - Screenshots: [30.2s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000604.jpg), [44.8s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000896.jpg); actions: Space ×2, ArrowDown, ArrowRight+Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 61.0–76.0s (15.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [61.0s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001220.jpg), [76.0s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001520.jpg); actions: Space ×3, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **death_or_restart 226.8–239.0s (12.2s):** At 239s the run is active with score 71; by 251.4s the title/restart screen shows score 94 and high score 106. Death occurred between samples. Repeated up/down patrol actions were present, but not ineffective because visible scores and player position changed substantially.
  - Screenshots: [226.8s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000004536.jpg), [239.0s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000004780.jpg); actions: ArrowUp ×3, ArrowDown ×2.
  - Cause (unknown): not established.
- **death_or_restart 275.2–287.4s (12.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [275.2s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000005504.jpg), [287.4s](../episodes/v260-20261221_164512-gcastarter_r01_04_off_line_off_line/screenshots/frame-000005748.jpg); actions: ArrowDown, Space, ArrowUp ×3.
  - Cause (unknown): not established.

### Visual summary

The episode starts on a title screen and repeatedly alternates between active runs and post-death title/restart screens. Active gameplay often shows score and player-position changes under inputs, so the repeated patrol actions cannot be characterized as having no visible result. The clearest recurring inefficiency is exploratory repetition and long gaps between decisions, but sampled screenshots do not support calling the active runs inert. Deterministic strategic latency: 29 requests/responses, mean 2.904209728585556s, p95 3.401663453085348s, max 5.993920003995299s; no failures or timeouts. Script validation failures: 7; execution failures: 0. Physical input feedback generally confirms requested signatures, though pending entries and idle scripts have no confirmed physical key input. Findings count is 29 with mean 72.0 words.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 003636f4b3464cd991c77cc0e9a5527f cited
- death_or_restart: unknown execution 3883f9ed51c140d09122378829cae5b1 cited
- repeating_actions_no_visible_result: unknown execution 3883f9ed51c140d091c77cc0e9a5527f cited
- no_input_active_gameplay: unknown execution 0438f21bdf534daaa1063b84527f8365 cited
- death_or_restart: unknown execution 2d50381f629a42c2beb0925cd9009499 cited

### Strategic LLM Memory

- **Average findings length:** 72.0 words across 29 response(s).
- **Useful discoveries:** The title screen explicitly explains controls and objective: arrows move, score is time spent on the line, staying on green preserves health, blue increases health, and orange drains health quickly. Supported by screenshot gga-1:off_line:4 and later gameplay. Effective long patrol evidence exists: for example score reaches 89 at gga-1:off_line:2536 and 79 at gga-1:off_line:3504 while player is on the line. Response 9ab79452bdde4a78ae7bfe7c39ae836b accurately carries the basic mechanics, although the exact long-patrol comparisons are based on samples not all directly reviewed in this set.
- **Redundant or stale information:** Repeated response findings keep restating the same mechanics and the early ‘combined key + Space caused erratic movement and death’ claim without fresh evidence or direct citation; e.g. response 848504deb43b4ce1b124636976b5ac67 and later responses. Also, calls to increase patrol duration persist after weaker outcomes and cannot be inferred from screenshot samples alone.
- **Incorrect observations:** Response 91e3813d5be04923b935b884b4a324a3 claims a black player and describes alternating nav actions as maintaining line position; the reviewed screenshots show the player can be visibly off-line at gga-1:off_line:1784, so this is not a consistently supported characterization. Response ecc22776938e4115b50f5e975b9323e3 infers poor movement from low pixel change for patrol-slow-2800, but ambient/sampled motion evidence is insufficient to establish that as a cause. Multiple requested screenshot IDs in findings were not in the reviewed set, so their visual claims cannot be verified here.
- **Useful knowledge retained across calls:** Basic controls and objective recur through the 29 findings; later responses preserve the line-survival objective and the use of alternating up/down patrols. The repeated strategy memory did not reliably preserve uncertainty: it often elevated unverified cause claims and extrapolated that longer patrols improve survival despite deaths and mixed scores.
- **Recommended improvements:** Require each new finding to distinguish directly reviewed screenshots from unreviewed request screenshots and to cite only supplied IDs. Carry forward only durable mechanic facts plus quantified, bounded observations; mark exploratory patrol-duration claims as uncertain until confirmed by sampled player/objective change. Avoid repeating causal claims about Space or action ineffectiveness absent visible causal evidence. Use deterministic latency/discrepancy metrics verbatim, and treat pending/unconfirmed physical inputs separately from confirmed physical feedback.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 730 |
| blarglike | 2.60s | N/A | 2.60s | 1 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 1.01s | N/A | 1.01s | 30 | 0 |
