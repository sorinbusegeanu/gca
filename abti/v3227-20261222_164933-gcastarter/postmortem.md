# Gameplay post-mortem analysis

## asteroid_capitalist — v3227-20261222_164933-gcastarter_r01_01_asteroid_capitalist

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~49.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** start_screen ~49.8s.

### Detected problems

- **start_screen 0.2–50.0s (49.8s):** The episode remained on the start screen while three confirmed left-click executions occurred. Their signatures requested a click at normalized [0.2,0.5] (confirmed physical position [320,500]), left of the visible centered PLAY button; the title screen persisted in the next samples. This directly supports ineffective click placement, not a game/input failure. Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:8, gga-1:asteroid_capitalist:12, gga-1:asteroid_capitalist:16, gga-1:asteroid_capitalist:20, gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:28; executions 9643a191bf69480c8c814e51decb3b7f, 25fe14d276e44e9695165f583728e0e6, b763964223004e62b517e8142b58cf4a.
  - Screenshots: [0.2s](../episodes/v3227-20261222_164933-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.4s](../episodes/v3227-20261222_164933-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg), [0.6s](../episodes/v3227-20261222_164933-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg); actions: left mouse ×2.
  - Cause (confirmed): The executed click position was left of the visible PLAY button, and the title screen remained in adjacent samples..

### Visual summary

Gameplay never started. Three confirmed left clicks targeted a position to the left of PLAY, then no further input occurred; all supplied later screenshots remain on the title screen and evaluator score samples stay at 0.0. Deterministic metrics: strategic LLM 6/6 responses, mean latency 5.418456938350573 s, p95/max 5.651893667993136 s; zero script validation/execution failures and zero requested/executed discrepancies. Strategic findings count is 0; average findings words is null. Requested left-click signatures and confirmed physical input agree for all three executions (200 ms each).

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The available reviewed screenshots clearly expose the centered PLAY control and instructions: WASD/arrows move, mouse aims/shoots (gga-1:asteroid_capitalist:4).
- **Redundant or stale information:** Repeatedly restating the same title-screen mechanics across responses added no new usable information (responses 890ed2b0f38c4d40aa508340302114cd, c05b5fe384244e4ca2e8f73656cbf01a, 518db61e364f4407b33c1cd4f2a7a56e, ba03553b40b4482bb01d9af0fb308bfb, 495a26be295143b382278a29f17acb25, 6acd1dd536ef49d0a4af592ca1b59bf2).
- **Incorrect observations:** Responses kept asserting the task was to click PLAY, but execution history was unavailable in every strategic request and the submitted clicks targeted normalized x=0.2, away from the centered button; thus the repeated diagnosis did not connect the actual action to the visual target. Requests at screenshot IDs 196, 364, 540, 716, and 888 were not among reviewed_screenshot_ids, so their claimed visual contents cannot be independently verified here. No claim that gameplay had started is supported.
- **Useful knowledge retained across calls:** The responses retained the same broad mechanics and recommendation but did not update based on persistent title-screen evidence or adjust the click location. Deterministic findings count: 0; average findings words: null.
- **Recommended improvements:** Provide recent execution history and cursor/coordinate calibration to strategic requests, and require the agent to compare the requested click point with the visible PLAY bounds. On repeated unchanged title-screen observations, identify the mismatch and recommend a click within the button rather than resubmit generic instructions. Keep unavailable request screenshot IDs explicitly marked unverified.

## blarglike — v3227-20261222_164933-gcastarter_r01_02_blarglike

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~1.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~7.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~41.0s, death_or_restart ~7.8s, start_screen ~1.0s.

### Detected problems

- **start_screen 0.2–1.2s (1.0s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v3227-20261222_164933-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [1.2s](../episodes/v3227-20261222_164933-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000024.jpg); actions: ArrowRight, ArrowRight+ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 35.0–42.8s (7.8s):** After battery depletion, the mission-success/restart screen is visible and unchanged across samples. This is lifecycle state, not active gameplay or input-free gameplay.
  - Screenshots: [35.0s](../episodes/v3227-20261222_164933-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000700.jpg), [36.2s](../episodes/v3227-20261222_164933-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000724.jpg), [37.8s](../episodes/v3227-20261222_164933-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000756.jpg); actions: ArrowDown+ArrowLeft ×4, idle.
  - Cause (confirmed): Battery reached 0 and the screen explicitly says mission success and press R to restart..

### Visual summary

The opening title screen transitions into active play by 1.2 s. The first run gains score 1 and later picks up battery, but remains on floor 1 and reaches battery 0; the mission-success screen follows. A restarted run is active by 42.8 s and shows rightward movement. Deterministic metrics: 5 strategic requests, 3 responses, 1 invalid response, 1 unanswered; mean latency 18.007323971328635 s and p95 35.92432552296668 s. Execution metrics report 57 completed steps, zero discrepancies, and one validation failure. Requested/confirmed physical inputs match in supplied traces. One strategic finding was returned, averaging 81.0 words; the invalid and unanswered responses are not additional findings.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution ae2c629cdf5446ccb9874785f8ccd3b8 cited
- repeating_actions_no_visible_result: unknown execution ed38af1d6d4c400a9b? cited

### Strategic LLM Memory

- **Average findings length:** 81.0 words across 1 response(s).
- **Useful discoveries:** Response da1ca14ae3c04639b6000f7df8e2373e supplied mechanics/objective hypotheses. Response 6d22b9b60d824a8cadf5ef2920682552 retained useful facts: battery 50/50, one-step movement costs, player identity, and stair/object cues. Its submitted history exposed leftward executions, but available reviewed screenshots only support a subset of its requested IDs; do not treat unreviewed observations as visual verification.
- **Redundant or stale information:** The initial “no prior execution data” note in da1ca14ae3c04639b6000f7df8e2373e became stale once response 6d22b9b60d824a8cadf5ef2920682552 had execution history. Repeating generic controls/objective text without updating position and remaining battery adds little.
- **Incorrect observations:** Response 6d22b9b60d824a8cadf5ef2920682552 called pink butterflies “flowers” and asserted that the white object was stairs; screenshots show pink entities and a stair-like icon, but their semantics are not independently established here. Its claim that left movement reduced battery from 50 to 48 is supported by screenshots 204 and 224, but those samples also show score changing from 0 to 1, so the move was not wholly ineffective. “No nutrient collection observed” is consistent with the displayed nutrient count staying at 1 in the reviewed active samples.
- **Useful knowledge retained across calls:** The later response preserved the battery/movement cost and map-objective framing from the earlier response, then recommended directional scripts. It did not clearly retain the wall-bump warning as a constraint, despite visible messages at screenshots 260 and 484. No later finding response is supplied to show correction or further learning.
- **Recommended improvements:** Ground each mechanic and object label in reviewed screenshots, explicitly mark uncertain icon semantics, and track player location, battery, score, floor, and message text after each action. Treat wall-bump text as direct evidence of a blocked attempted move, but do not generalize beyond the associated execution. Reconcile strategic-history screenshot IDs with the reviewed set before making claims. On long model latency, avoid overstating the resulting action period; use deterministic latency values unchanged.

## cavebots — v3227-20261222_164933-gcastarter_r01_03_cavebots

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~1.1s across 1 interval(s).
- **Time without input during active gameplay:** ~2.2s across 1 interval(s).
- **Approximate state time:** active_gameplay ~49.8s.

### Detected problems

- **no_input_active_gameplay 37.6–39.8s (2.2s):** Trace reports an input-free interval during active play. The adjacent screenshots remain in the live game; nothing indicates a pause or lifecycle screen. It may have been intentional waiting, and the score/resource increase is passive rather than evidence of input effectiveness.
  - Screenshots: [38.4s](../episodes/v3227-20261222_164933-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000768.jpg), [41.0s](../episodes/v3227-20261222_164933-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000820.jpg), [36.0s](../episodes/v3227-20261222_164933-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000720.jpg); actions: left mouse ×9, r ×5, ArrowUp+w ×3.
  - Cause (unknown): not established.
- **repeating_actions_no_visible_result 49.0–50.0s (1.1s):** Repeated left clicks continue against the unreachable block with no objective/resource result. Interval clipped to the 50-second episode end; further trace activity after the episode is excluded.
  - Screenshots: [47.8s](../episodes/v3227-20261222_164933-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000956.jpg), [49.8s](../episodes/v3227-20261222_164933-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000996.jpg); actions: left mouse ×3.
  - Cause (confirmed): The visible target is explicitly unreachable and the screen reports it cannot be dug..

### Visual summary

Gameplay was active throughout the supplied samples: no observed start/title, menu, death, or restart screens. The player/camera moved at points, but repeated digging clicks continued despite explicit unreachable/can't-dig feedback, with no iron or stone collected. HUD energy increases are passive. Deterministic metrics: 2 strategic requests, 0 responses, 1 failed and 1 unanswered; findings_count 0 and average_findings_words null. All 120 completed script steps had zero validation or execution failures and zero requested/executed discrepancies. Requested inputs were physically confirmed in the supplied steps; the pending click execution 4b08... is not confirmed and is not relied on as executed evidence.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 1f6dda15a3bf4f? cited
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Visible feedback is explicit: “Unreachable block” and “Error: can't dig here” appear repeatedly, establishing a blockage for the attempted dig interactions. Some directional inputs plausibly changed the camera/position, but that is distinct from resource progress.
- **Redundant or stale information:** No strategic responses or findings were returned, so there is no prior strategic advice to identify as redundant or stale.
- **Incorrect observations:** No incorrect strategic observations can be established because no strategic findings/responses were returned. Treating passive energy increases or camera movement as evidence that digging clicks worked would be incorrect.
- **Useful knowledge retained across calls:** No findings were returned, so no useful strategic knowledge was retained into subsequent responses.
- **Recommended improvements:** Provide screenshot-backed strategy promptly when the LLM is available; explicitly interpret unreachable/can't-dig feedback as a reason to abandon that target, and distinguish camera movement and passive energy from resource/objective gains. Preserve deterministic latency as unavailable (count 0; mean/p95/max null), rather than estimating it.

## off_line — v3227-20261222_164933-gcastarter_r01_04_off_line

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~2.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~9.2s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~1.6s across 1 interval(s).
- **Time without input during active gameplay:** ~4.8s across 3 interval(s).
- **Approximate state time:** active_gameplay ~38.0s, death_or_restart ~9.2s, start_screen ~2.6s.

### Detected problems

- **start_screen 0.2–2.8s (2.6s):** Initial title/instructions screen explicitly asks for Space to start; Space was executed before active gameplay began.
  - Screenshots: [0.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [2.8s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000056.jpg); actions: Space, ArrowDown+ArrowRight ×3.
  - Cause (unknown): not established.
- **death_or_restart 5.2–7.2s (2.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [5.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000104.jpg), [7.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000144.jpg); actions: Space, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 14.2–16.6s (2.4s):** Gameplay score reaches 39, then title/restart screen retains score/highscore 39. A Space input occurs before the next active sample.
  - Screenshots: [14.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000284.jpg), [16.6s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000332.jpg); actions: ArrowLeft, Space, ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 24.6–27.2s (2.6s):** Title/restart screen follows active gameplay; Space is executed before the next active sample.
  - Screenshots: [24.6s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000492.jpg), [27.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000544.jpg); actions: Space, ArrowDown ×3.
  - Cause (unknown): not established.
- **death_or_restart 36.4–38.6s (2.2s):** Score resets from 18 to 3 and gameplay resets, establishing a death/restart transition; title screen itself is first sampled at the next interval boundary only indirectly by trace, so this is a likely lifecycle failure.
  - Screenshots: [36.4s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000728.jpg), [38.6s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000772.jpg); actions: Space, ArrowDown+ArrowRight ×3.
  - Cause (likely): not established.
- **no_input_active_gameplay 3.6–5.0s (1.4s):** No physical input during the interval bounded by active gameplay samples. Inputs resume near the end; cannot determine whether the gap was intentional.
  - Screenshots: [5.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000104.jpg), [2.8s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000056.jpg), [7.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000144.jpg); actions: ArrowRight, Space ×2, ArrowDown+ArrowRight ×4, idle ×3, ArrowLeft+ArrowUp ×2, ArrowRight+ArrowUp ×4, ArrowUp ×5.
  - Cause (unknown): not established.
- **no_input_active_gameplay 18.4–19.8s (1.4s):** Active gameplay visible before and after a gap with no physical input; the score later falls, but the screenshot interval does not establish why. Intentional waiting cannot be excluded.
  - Screenshots: [18.4s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000368.jpg), [21.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000424.jpg), [16.6s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000332.jpg); actions: ArrowDown+ArrowLeft, ArrowLeft ×2, Space ×3, ArrowRight ×5, idle ×3, ArrowDown+ArrowRight ×5, ArrowUp, ArrowRight+ArrowUp ×4.
  - Cause (unknown): not established.
- **no_input_active_gameplay 44.4–46.4s (2.0s):** The sampled state is gameplay and the trace shows no physical input through most of this interval; Space at 46.02 occurs before the next screenshot. This may be a restart attempt, but the images do not show a title screen here.
  - Screenshots: [44.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000884.jpg), [42.4s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000848.jpg); actions: ArrowUp ×4, Space ×2, ArrowRight ×5, idle ×4.
  - Cause (unknown): not established.
- **repeating_actions_no_visible_result 42.3–43.9s (1.6s):** Repeated Right inputs yield no apparent objective progress: score stays low and the sampled player is not visibly closer to the green line.
  - Screenshots: [42.4s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000848.jpg), [44.2s](../episodes/v3227-20261222_164933-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000884.jpg); actions: ArrowRight ×5.
  - Cause (likely): not established.

### Visual summary

The episode repeatedly starts and ends short runs, with apparent run endings around scores 8, 39, 6, and 18. Several repeated directional inputs leave the player off the green line without clear objective progress. Some score rises are associated with successful line positioning, so those intervals are not labeled ineffective. Deterministic metrics: strategic LLM 6 requests, 1 response, 1 finding set, mean/p95/max latency 2.9625942920101807s; script execution 100 completed, 0 discrepancies/failures, and 214 confirmed-input observations. The sole response (49ae81acb3e54b12a3264dd725090f99) returned no findings (deterministic findings_count=0, average_findings_words=null). Its request screenshot gga-1:off_line:916 was not in reviewed_screenshot_ids, and execution history was unavailable, so its claimed mechanics cannot be treated as visually verified by this review.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: unknown execution e15df979c45948cd95296448d639e916 cited
- repeating_actions_no_visible_result: unknown execution bd950c799ed944cfa16fe066f704bca3 cited
- repeating_actions_no_visible_result: unknown execution 5d012d86ec70421383b8e12aa51ac70a cited
- repeating_actions_no_visible_result: unknown execution 91e253656c1a491f94b1b1a2e2a9 cited
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Response 49ae81acb3e54b12a3264dd725090f99 states controls and mechanics consistent with the visible instruction screen gga-1:off_line:4: Space start/restart, arrow movement, score for time on the line, blue squares restore health, orange squares drain it. These are useful contextual hypotheses, but that response cites an unreviewed request screenshot (916) and had no execution history available. The supplied screens independently show title instructions and gameplay score/line imagery.
- **Redundant or stale information:** Only one response exists; its 'None yet' findings are not stale relative to prior strategic findings because there were none. The mechanics and objective text largely restate the title-screen instructions; no evidence that memory was carried forward in a later response.
- **Incorrect observations:** The response says 'Score is time on green line,' yet no strategic findings were returned and it does not identify observed actions/outcomes. Treat this as a claimed mechanic rather than a verified finding from screenshot 916, which is not among reviewed screenshots. Deterministic trace indicates 6 requests but only 1 response; no later response tests retention.
- **Useful knowledge retained across calls:** No findings were returned (findings_count=0; average_findings_words=null). There is no subsequent strategic response demonstrating retention. The single response names relevant mechanics but provides no concrete execution-linked tactical guidance.
- **Recommended improvements:** Include only request screenshots actually in the reviewed set or explicitly mark unseen observations unverified; supply execution history to strategic analysis. Convert visible mechanics into testable guidance (maintain alignment with green line, adjust when visibly off-line, prioritize blue pickups and avoid orange hazards), and tie recommendations to observed score/player-position outcomes. Track whether later responses reuse or revise prior findings rather than inferring retention from a single response.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 8.60s | 8.00s | 8.30s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 1.25s | N/A | 1.25s | 8 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 176 | 0 | 0 | 0 | 0 |
| blarglike | 182 | 0 | 0 | 0 | 0 |
| cavebots | 241 | 0 | 0 | 0 | 0 |
| off_line | 246 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments and measurement effectiveness

Percentages by outcome use assessed executions; coverage uses eligible execution IDs.

| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 2/52 (3.8%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (100.0%) | cpu-keys-60ad2e8680f4: 0/0 |
| cavebots | 0/117 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/86 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 2/2 (100.0%) | 0/2 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) |
| cavebots | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

A03 outcome labels are inferences; directly reviewed means exact execution and observation references passed validation.

| Game | Directly reviewed | Inferred outcomes | No visual evidence | Unreviewed | Invalid references | Ambiguous references |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 |
| blarglike | 0 | 2 | 2 | 1 | 1 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, script, execution, physical evidence and A03 outcome.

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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0308 | 0.0347 | 0.0347 | 6 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0001 | 0.0001 | 0.0001 | 6 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0317 | 0.1088 | 0.1088 | 6 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0000 | 176 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 6 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.0879 | 0.1688 | 0.2094 | 176 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0152 | 0.0831 | 0.0831 | 6 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 2.0000 | 2.0000 | 176 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0004 | 0.0016 | 0.0046 | 176 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0679 | 10.1161 | 10.1161 | 5 |
| asteroid_capitalist | Strategic inference duration (P10) | 5.4033 | 5.7186 | 5.7186 | 6 |
| asteroid_capitalist | Total strategic request duration (P11) | 5.4433 | 5.7457 | 5.7457 | 6 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 100.6759 | 187.2557 | 237.7582 | 176 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 100.6759 | 187.2557 | 237.7582 | 176 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 5 | 5 |
| asteroid_capitalist | Delayed `6acd1dd536ef49d0a4af592ca1b59bf2`: 10.116s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0001, P03=0.0327, P04=0.0000, P05=0.0000, P06=0.0808, P07=0.0831, P08=2.0000, P08_processing_duration=0.0003, P09=10.1161, P10=5.5359, P11=5.5686, P12=100.3792, P12_agent_process=100.3792 | 1 |
| asteroid_capitalist | Delayed `518db61e364f4407b33c1cd4f2a7a56e`: 10.110s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0001, P03=0.1088, P04=0.0000, P05=0.0000, P06=0.1191, P07=0.0011, P08=2.0000, P08_processing_duration=0.0004, P09=10.1102, P10=5.2865, P11=5.3954, P12=100.9728, P12_agent_process=100.9728 | 1 |
| asteroid_capitalist | Delayed `495a26be295143b382278a29f17acb25`: 10.068s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0001, P03=0.0302, P04=0.0000, P05=0.0000, P06=0.0906, P07=0.0369, P08=2.0000, P08_processing_duration=0.0008, P09=10.0679, P10=5.3282, P11=5.3584, P12=100.6073, P12_agent_process=100.6073 | 1 |
| asteroid_capitalist | Delayed `c05b5fe384244e4ca2e8f73656cbf01a`: 10.057s vs 10.000s | N/A | N/A | P01=0.0268, P02=0.0001, P03=0.0272, P04=0.0000, P05=0.0000, P06=0.1170, P07=0.0293, P08=1.0000, P08_processing_duration=0.0006, P09=10.0569, P10=5.7186, P11=5.7457, P12=100.2280, P12_agent_process=100.2280 | 1 |
| asteroid_capitalist | Delayed `ba03553b40b4482bb01d9af0fb308bfb`: 10.032s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0001, P03=0.0308, P04=0.0000, P05=0.0000, P06=0.1158, P07=0.0004, P08=2.0000, P08_processing_duration=0.0044, P09=10.0315, P10=5.3510, P11=5.3818, P12=99.8642, P12_agent_process=99.8642 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0670 | 0.3080 | 0.3080 | 5 |
| blarglike | Strategic prompt construction (P02) | 0.0006 | 0.0014 | 0.0014 | 5 |
| blarglike | Scheduled to inference submission (P03) | 0.0678 | 0.3137 | 0.3137 | 5 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0001 | 182 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 3 |
| blarglike | Gameplay callback duration (P06) | 0.0689 | 0.1413 | 0.5014 | 182 |
| blarglike | Event loop scheduling delay (P07) | 0.0002 | 2.8810 | 2.8810 | 4 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 7.0000 | 182 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0016 | 0.0054 | 182 |
| blarglike | Strategic request interval (P09) | 11.5962 | 36.2974 | 36.2974 | 4 |
| blarglike | Strategic inference duration (P10) | 9.4175 | 35.9836 | 35.9836 | 4 |
| blarglike | Total strategic request duration (P11) | 9.4676 | 36.2612 | 36.2612 | 4 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 101.2448 | 194.3340 | 202.5841 | 182 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.2448 | 194.3340 | 202.5841 | 182 |
| blarglike | Delayed strategic requests | N/A | N/A | 3 | 3 |
| blarglike | Delayed `5a0dbbc50d8e4677b82ee9cecbe5e8cc`: 36.297s vs 10.000s | N/A | N/A | P01=0.3080, P02=0.0014, P03=0.3137, P04=0.0000, P06=0.0965, P07=2.8810, P08=3.0000, P08_processing_duration=0.0006, P09=36.2974, P12=91.6797, P12_agent_process=91.6797 | 1 |
| blarglike | Delayed `aa52eaef86a847b1ba2422955f862132`: 13.159s vs 10.000s | N/A | N/A | P01=0.2764, P02=0.0008, P03=0.2776, P04=0.0000, P05=0.0001, P06=0.0490, P07=0.0000, P08=2.0000, P08_processing_duration=0.0007, P09=13.1592, P10=35.9836, P11=36.2612, P12=100.6584, P12_agent_process=100.6584 | 1 |
| blarglike | Delayed `c3f3e31456bf4cad954689d77ca04209`: 10.033s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0001, P03=0.0324, P04=0.0000, P06=0.0365, P07=0.0004, P08=2.0000, P08_processing_duration=0.0007, P09=10.0332, P10=5.9535, P11=5.9859, P12=102.0804, P12_agent_process=102.0804 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.2797 | 0.2891 | 0.2891 | 2 |
| cavebots | Strategic prompt construction (P02) | 0.0013 | 0.0013 | 0.0013 | 2 |
| cavebots | Scheduled to inference submission (P03) | 0.2816 | 0.2908 | 0.2908 | 2 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0002 | 241 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 1 |
| cavebots | Gameplay callback duration (P06) | 0.0606 | 0.1009 | 0.1443 | 241 |
| cavebots | Event loop scheduling delay (P07) | 0.0017 | 0.0017 | 0.0017 | 1 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 241 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0014 | 0.0043 | 241 |
| cavebots | Strategic request interval (P09) | 40.2566 | 40.2566 | 40.2566 | 1 |
| cavebots | Strategic inference duration (P10) | 39.9657 | 39.9657 | 39.9657 | 1 |
| cavebots | Total strategic request duration (P11) | 40.2382 | 40.2382 | 40.2382 | 1 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 101.8773 | 201.2272 | 208.8053 | 241 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 101.8773 | 201.2272 | 208.8053 | 241 |
| cavebots | Delayed strategic requests | N/A | N/A | 1 | 1 |
| cavebots | Delayed `94235d60f3754ab184f771ff1557f5f5`: 40.257s vs 10.000s | N/A | N/A | P01=0.2891, P02=0.0013, P03=0.2908, P04=0.0000, P06=0.0332, P07=0.0017, P08=2.0000, P08_processing_duration=0.0008, P09=40.2566, P12=102.8701, P12_agent_process=102.8701 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0002 | 0.0008 | 0.0008 | 6 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0006 | 0.0006 | 6 |
| off_line | Scheduled to inference submission (P03) | 0.0009 | 0.0018 | 0.0018 | 6 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0001 | 246 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 1 |
| off_line | Gameplay callback duration (P06) | 0.0283 | 0.0713 | 0.1410 | 246 |
| off_line | Event loop scheduling delay (P07) | 2.5000 | 22.7124 | 22.7124 | 6 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 246 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0002 | 0.0004 | 0.0007 | 246 |
| off_line | Strategic request interval (P09) | 9.8507 | 12.1728 | 12.1728 | 5 |
| off_line | Strategic inference duration (P10) | 3.8671 | 12.1719 | 12.1719 | 6 |
| off_line | Total strategic request duration (P11) | 3.8680 | 12.1737 | 12.1737 | 6 |
| off_line | Agent/OCR worker CPU utilization (P12) | 101.6961 | 112.6904 | 197.7277 | 246 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.6961 | 112.6904 | 197.7277 | 246 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `37b04ab5e4c4497ea5f66025aaada7be`: 12.173s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0004, P03=0.0008, P04=0.0000, P06=0.0256, P07=0.0008, P08=2.0000, P08_processing_duration=0.0002, P09=12.1728, P10=7.3248, P11=7.3257, P12=100.9509, P12_agent_process=100.9509 | 1 |
| off_line | Delayed `31199b3bfe824d1dbb531f03397bf6af`: 10.690s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0001, P03=0.0008, P04=0.0000, P06=0.0615, P07=22.7124, P08=2.0000, P08_processing_duration=0.0003, P09=10.6900, P10=3.8338, P11=3.8346, P12=100.5394, P12_agent_process=100.5394 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
