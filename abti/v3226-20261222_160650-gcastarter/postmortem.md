# Gameplay post-mortem analysis

## asteroid_capitalist — v3226-20261222_160650-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~99.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** start_screen ~99.8s.

### Detected problems

- **start_screen 0.2–100.0s (99.8s):** The episode remained on the initial title/start screen for its full duration. Three confirmed left-button holds targeted normalized position [0.2,0.5] (physical pixels [320,500]), left of the visible centered PLAY button; none plausibly caused a state transition. The subsequent no-input period is not active gameplay: every reviewed sample still shows the start screen. Score remained 0. The exact reason the intended click did not activate PLAY is not established.
  - Screenshots: [0.2s](../episodes/v3226-20261222_160650-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.4s](../episodes/v3226-20261222_160650-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg), [0.6s](../episodes/v3226-20261222_160650-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg); actions: left mouse ×2.
  - Cause (unknown): not established.

### Visual summary

No active gameplay, death/restart screen, or menu beyond the initial title/start screen is visible. The three executed left-button actions did not cause a visible objective-relevant change; later inactivity occurred while the title screen persisted, so it is not no-input active gameplay. Deterministic metrics: 16 strategic requests, 15 responses, 1 unanswered; mean latency 6.403597724678305 s, p95 6.569863692042418 s, max 6.569863692042418 s. Script execution had 0 validation failures and 0 execution failures; all 3 verified steps completed with no requested/physical discrepancies. Strategic findings count is 0; average findings words is null.

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Response 556ffc396dc24f0f9681a047b37b600f states that PLAY begins gameplay and WASD/arrows move, mouse aims/fires. The visible screenshots independently confirm the PLAY button and controls, and the executed inputs confirm left-button holds were physically delivered.
- **Redundant or stale information:** Later responses repeatedly restate the start-screen mechanics and objective without adding a tested interaction or using available execution history (e.g. 6a43bc2be87f4be4b8132c2d91beda53, f4e335fb4a5e4e0c94fb1db3c869cfd7, and f01ae52273964122bd63b5b420cb006e).
- **Incorrect observations:** Requests tied to screenshots such as gga-1:asteroid_capitalist:164, :296, and :1876 are not in reviewed_screenshot_ids, so their claimed visual details cannot be verified here. Across supplied reviewed screenshots, the PLAY button stays visible, but it is not evidence of active gameplay. The left-button actions targeted [320,500], whereas PLAY is centered near x=800; physical input is confirmed but a successful Play click is not. Thus repeated assertions that the game had not started are supported, while any implication that those clicks attempted the visible button is not.
- **Useful knowledge retained across calls:** The later responses consistently retained the start-screen interpretation and PLAY objective (for example 984f21ed240e49079801318f2211633b and 6aedc6499bda4befa81c572616f764da), but did not adapt the click location using execution evidence. No findings were returned: deterministic findings_count is 0 and average_findings_words is null.
- **Recommended improvements:** Require the agent to ground each state claim in a reviewed screenshot ID, distinguish unreviewed request screenshots, and compare requested mouse coordinates with the visible button bounds before repeating a click. After an unsuccessful action, use the next visual sample to revise the target rather than replaying stale mechanics. Keep findings count and latency sourced from deterministic metrics; do not infer active gameplay from moving background objects.

## blarglike — v3226-20261222_160650-gcastarter_r01_02_blarglike

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 12 change(s) across Battery: 4 increased and 8 decreased; maximum values changed in 0 reading(s); 12 change(s) overlap verified script executions. Progress attribution: 0 passive, 8 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~1.6s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~98.2s, start_screen ~1.6s.

### Detected problems

- **start_screen 0.2–1.8s (1.6s):** Episode begins on the title screen with “Press Any Key to Begin!”; gameplay is not yet active in the initial sample.
  - Screenshots: [0.2s](../episodes/v3226-20261222_160650-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [1.8s](../episodes/v3226-20261222_160650-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000036.jpg); actions: ArrowRight, ArrowRight+ArrowUp.
  - Cause (unknown): not established.

### Visual summary

The episode begins on a title screen, then has a long input-free active interval before movement. The agent eventually reaches the success state twice, but repeatedly spends battery on navigation with score fixed at 1 and misses the stairs/objective route. An explicit wall-collision message supports the ArrowLeft failure segment. Later action-free intervals are visible in the trace; intent is unclear. Deterministic metrics: 8 strategic requests, 3 responses, latency mean 27.79320601866736 s, p95/max 36.978499724995345 s; 1 invalid and 1 unanswered request; script validation failures 1, execution failures 0, step counts 83 completed and 1 unverified, no requested/executed discrepancies. Findings count is 2, average 77.5 words.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: unknown execution 01410ce5e0044950ba7c4732515ad151 cited
- repeating_actions_no_visible_result: unknown execution 3fbe5a62c1d2459bad0e114969a432cb cited
- no_input_active_gameplay: unknown execution c4e0bffe700247f9a8d947253980c122 cited
- repeating_actions_no_visible_result: unknown execution 86a02ca167ca4232b8c268c326abfb06 cited
- no_input_active_gameplay: unknown execution 691f562231384adcb4533bf5948f098f cited

### Strategic LLM Memory

- **Average findings length:** 77.5 words across 2 response(s).
- **Useful discoveries:** Response 387580e51deb4f96ab5205800333fe7e correctly notes that idle scripts do not advance gameplay and arrow inputs move the player. Response 9d1303443e794cefb421cff7c7b6938f preserves battery depletion, score formula, pickups, and the wall-collision observation. Its “ArrowLeft caused erratic battery changes” language is imprecise, but the explicit collision message is supported by gga-1:blarglike:320.
- **Redundant or stale information:** The second response repeats most of the first response’s mechanics and objective notes. Early battery-50/score-0 mechanics became stale after the first successful run and restart; the HUD at gga-1:blarglike:1040 confirms the reset while the high score persists.
- **Incorrect observations:** The first finding says ArrowUp moved the player away from useful items, but the associated submitted history supports only a movement effect, not that it was away from useful targets. The second finding suggests ArrowLeft caused erratic battery changes; battery declines largely track movement costs, and the explicit evidence only establishes wall collision. “Orange items are batteries” and “blue square is exit” may be plausible from public/game context, but neither is established by the two strategic responses’ supplied reviewed screenshots as a successful pickup/exit interaction. The action-free interval 46.2–51.0 is not evidenced as a pause/menu; it is a trace gap during active play.
- **Useful knowledge retained across calls:** The second response retained the prior movement/idle distinction and added mechanics/objective details. Deterministic findings count and average are 2 and 77.5 words. Although the later response histories request unreviewed screenshots, only the listed reviewed screenshots support direct visual verification; neither finding is independently validated from its unreviewed request frames here.
- **Recommended improvements:** Keep mechanics claims tied to explicit HUD deltas or confirmed input feedback; separate “movement occurred” from “movement advanced the objective.” Preserve a compact run-state ledger with floor, score, battery, and whether the current screen is active, success, or restart. Mark direction-to-target and wall-collision causes only when the relevant reviewed frame and specific execution pair establish them. Do not treat a trace-level gap as intentional waiting or a menu without an in-gap screenshot. Include evidence eligibility in strategic memory: request screenshot IDs outside reviewed_screenshot_ids are unverified. Retain confirmed findings while aging out transient battery/score state after a restart.

## cavebots — v3226-20261222_160650-gcastarter_r01_03_cavebots

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 3 explicit OCR failure-message assessment(s).
- **By message:** Error: can't dig here: 3.
- **By script:** cpu-click-4a394fc30004: 1; cpu-click-b2c693d38aa3: 1; cpu-click-d4c21339efa9: 2; cpu-click-f569cb9f91ba: 2.
- **Repeated executions on the same message:** Error: can't dig here / cpu-click-4a394fc30004: 4 distinct executions; Error: can't dig here / cpu-click-d4c21339efa9: 2 distinct executions; Error: can't dig here / cpu-click-f569cb9f91ba: 5 distinct executions.

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** ~3.2s across 1 interval(s).
- **Time repeating actions without visible results:** ~6.7s across 1 interval(s).
- **Time without input during active gameplay:** ~0.6s across 1 interval(s).
- **Approximate state time:** active_gameplay ~96.6s, menu ~3.2s.

### Detected problems

- **menus 96.8–100.0s (3.2s):** Sampled screenshots remained in the menu state.
  - Screenshots: [96.8s](../episodes/v3226-20261222_160650-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001936.jpg); actions: left mouse ×2.
  - Cause (unknown): not established.
- **repeating_actions_no_visible_result 45.9–52.6s (6.7s):** Repeated ArrowUp+W inputs produce camera movement only; no construction or objective change is visible. W's intended effect is not established by these samples.
  - Screenshots: [44.6s](../episodes/v3226-20261222_160650-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000892.jpg), [49.6s](../episodes/v3226-20261222_160650-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000992.jpg), [53.2s](../episodes/v3226-20261222_160650-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001064.jpg); actions: ArrowUp+w ×5.
  - Cause (unknown): not established.
- **no_input_active_gameplay 96.2–96.8s (0.6s):** Input-free ending interval. Final reviewed gameplay sample is active gameplay at 96.8 s and the trace has no input from 96.2 to stop at 100.0; the cause is not established and it may be intentional. The Credits menu is shown at the final supplied screenshot (93.8 s observation/sample context), so the post-game state may explain the inactivity, but the exact transition timing is unavailable.
  - Screenshots: [96.8s](../episodes/v3226-20261222_160650-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001936.jpg), [91.4s](../episodes/v3226-20261222_160650-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001828.jpg); actions: left mouse ×5.
  - Cause (unknown): not established.

### Visual summary

The episode begins directly in active gameplay with a tutorial overlay, not a start screen. Multiple clicks target unreachable blocks and produce explicit “can't dig here” feedback. Later camera motion and repeated clicks/keys do not establish objective progress; Energy increases passively. The inspected gameplay screenshots show no menu until the post-game Credits screen; input-free time at the end may be intentional and is not causally determined. The physical trace reports 89 completed steps, zero execution failures/discrepancies, and one unanswered strategic request. Strategic model latency is reported deterministically: 3 responses, mean 44.757 s, p95/max 54.222 s. Three findings were returned (mean 73.33 words). Requested physical inputs match confirmed physical feedback in the supplied records; no execution discrepancy is reported.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 06ee76bc2c2e4eb1809dd0d3112365a9 cited
- repeating_actions_no_visible_result: unknown execution 2aab32c5c837e351? cited
- repeating_actions_no_visible_result: unknown execution 564b5998039f47bba6bd? cited
- repeating_actions_no_visible_result: unknown execution 2d1f1b3a7f654f0e806415cb3dab79c9 cited
- repeating_actions_no_visible_result: unknown execution 4e92d30704f24448a8bbaab6 cited
- menus: unknown execution 34c057dee1244dc6ad102146cd0f625a cited

### Strategic LLM Memory

- **Average findings length:** 73.3 words across 3 response(s).
- **Useful discoveries:** Response a4666a08d1ee4c4b9fbd3b04f0df81e1 correctly identified the explicit invalid-dig feedback and the tutorial instruction to hover for contextual hints. Response d790219b31f64e7f98f72ff6f1c0e959 later recognized the RMB-to-move tooltip, and the reviewed screenshot gga-1:cavebots:1248 visibly confirms that hint. The exact metrics say 3 findings, average 73.333 words; 4 requests, 3 responses, 1 unanswered.
- **Redundant or stale information:** The later response repeated the same failed-click and resource observations without narrowing coordinates or target selection. Its claim of a confirmed camera-scroll mechanic and objectives such as digging east/building generators is beyond the supplied screenshots’ evidence. Response 8505ddd5fce64f10b4543d4824ff0c0f has no reviewed screenshots in its request set, so its conclusions about that unreviewed span cannot be considered visually verified here.
- **Incorrect observations:** The first response a4666a08d1ee4c4b9fbd3b04f0df81e1 called the (0.375,0.8) clicks effective/maybe digging based on pixel change, but supplied frames show persistent unreachable/invalid-target feedback and no excavation. The second response d790219b31f64e7f98f72ff6f1c0e959 treated ArrowUp as effective navigation from pixel changes; these could be camera movement, not progress. Its “combined ArrowUp+w causes errors” is not substantiated by the supplied reviewed screenshots. The final strategic response 8505ddd5fce64f10b4543d4824ff0c0f inferred a later gameplay state despite its screenshot IDs not being among reviewed_screenshot_ids. Any analysis using it must remain unverified.
- **Useful knowledge retained across calls:** The later response retained the valid caveat that Energy increases passively and repeated left-clicks at the same target did not yield visible progress. It also retained the Forest-area RMB hint, but did not correctly translate it into matching RMB input: the observed later actions are left-clicks, not right-clicks. Thus useful knowledge was partially retained but did not lead to an effective action in the supplied trace.
- **Recommended improvements:** Require each “effective” label to identify a specific objective-relevant visual delta, not generic pixel difference, score, or passive resource accumulation. When tooltip text gives a direct control instruction (here, RMB to move), compare it explicitly with the confirmed physical button before claiming success or failure. Keep conclusions scoped to reviewed screenshot IDs; flag request screenshots outside the reviewed set as not visually assessed. Separate camera motion from player/core movement and avoid asserting objective strategy absent direct evidence. Preserve confirmed invalid-action messages as blocking evidence even when unrelated passive progress occurs.

## off_line — v3226-20261222_160650-gcastarter_r01_04_off_line

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~3.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.0s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~2.5s across 1 interval(s).
- **Time without input during active gameplay:** ~3.6s across 1 interval(s).
- **Approximate state time:** active_gameplay ~83.8s, death_or_restart ~13.0s, start_screen ~3.0s.

### Detected problems

- **start_screen 0.2–3.2s (3.0s):** Initial OFF LINE title screen before gameplay; space prompt is visible. Space input occurs at approximately 0.48s, initiating play by the next sample.
  - Screenshots: [0.2s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [3.2s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000064.jpg); actions: Space, ArrowDown+ArrowRight ×4.
  - Cause (unknown): not established.
- **death_or_restart 13.8–16.8s (3.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [13.8s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000276.jpg), [16.8s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000336.jpg); actions: ArrowUp ×5.
  - Cause (unknown): not established.
- **death_or_restart 86.8–91.8s (5.0s):** The title/restart screen is visible after active gameplay, with score 12 and highscore 73.
  - Screenshots: [86.8s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001736.jpg), [91.8s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001836.jpg); actions: ArrowRight+ArrowUp ×5.
  - Cause (unknown): not established.
- **death_or_restart 95.0–100.0s (5.0s):** The game returns to its title/restart screen after active gameplay; the next sample is again active with score 3. This indicates a restart occurred, but the cause is not directly established.
  - Screenshots: [95.0s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001900.jpg), [99.8s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001996.jpg); actions: Space ×2, ArrowRight ×2.
  - Cause (unknown): not established.
- **repeating_actions_no_visible_result 19.1–21.7s (2.5s):** Five repeated ArrowRight executions produce no visible objective-relevant change: score is 33 at both adjacent gameplay samples and the player remains off the green line. The same-direction input does not restore line alignment; intended movement outcome is uncertain.
  - Screenshots: [19.0s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000380.jpg), [21.8s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000436.jpg); actions: ArrowRight ×5.
  - Cause (unknown): not established.
- **no_input_active_gameplay 34.2–37.8s (3.6s):** Gameplay remains active during a no-input period (the player and green line remain visible); score rises from 7 to 31 across the sampled interval. This appears to be intentional waiting or passive accumulation rather than a lifecycle screen, but no objective-relevant input is shown.
  - Screenshots: [36.2s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000724.jpg), [40.0s](../episodes/v3226-20261222_160650-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000800.jpg); actions: Space, idle ×5, ArrowRight+ArrowUp ×5, ArrowDown+ArrowRight.
  - Cause (unknown): not established.

### Visual summary

Gameplay cycles repeatedly through a title screen and active play. Repeated directional inputs often coincide with score increases, so they are not labeled ineffective where progress is visible; two repeated groups show no score or apparent objective change. Several short no-input periods occur in active gameplay, notably around 34.2–37.8s, where the score rises passively, consistent with intentional waiting. Deterministic metrics report 11 strategic requests, 0 responses, 1 unanswered request; latency count is 0 (mean, p95 and max null). Script execution reports 115 completed steps, no failures or requested/executed discrepancies. No strategic findings were returned (findings_count 0; average_findings_words null). Requested inputs and confirmed physical feedback match for completed directional and Space actions; idle actions have no confirmed physical input. The screenshot review set contains the supplied samples only; unreviewed observations are not treated as verified.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution cb47e92e1eb84fcd993562d82568287e falls outside the problem interval
- death_or_restart: unknown execution 7290305c52144bffbe93a0121713f184 cited
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The visual instruction screen in gga-1:off_line:4 establishes the game’s controls and objective: arrow keys move the player, score reflects time on the line, green-line alignment matters for health, blue squares increase health, and orange squares drain it. Repeated-action checks must be judged against these goals, not score alone. Idle inputs can still coincide with passive score gains and must not be called action-effective on that basis.
- **Redundant or stale information:** The strategic findings list is empty, so there are no returned findings to compare against the reviewed screenshots or submitted executions. The supplied 24 reviewed screenshot IDs cover the requested screenshot set; no screenshot outside that set is asserted as visually reviewed.
- **Incorrect observations:** No prior strategic response or finding is available to establish incorrect interpretations. In particular, score movement during idle is not evidence that idle input caused progress, and score resets alone do not establish a confirmed causal action.
- **Useful knowledge retained across calls:** No strategic knowledge was returned in a subsequent response: findings_count is 0 and average_findings_words is null. The gameplay controls and objective remain directly supported by the initial title/instruction screenshot, not by retained strategic output.
- **Recommended improvements:** Return actionable strategic findings when evidence supports them; distinguish confirmed physical-input feedback from requested signatures; and compare each repeated signature against line position and lifecycle state as well as score. Preserve uncertainty when a score reset occurs without a directly visible causal event, and identify idle intervals as likely intentional where active gameplay persists and score passively accumulates.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 8.00s | 5.90s | 6.60s | 3 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | 2.68s | 4.10s | 2.89s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 126 | 0 | 0 | 0 | 0 |
| blarglike | 217 | 0 | 137 | 0 | 0 |
| cavebots | 185 | 0 | 273 | 244 | 244 |
| off_line | 313 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments and measurement effectiveness

Percentages by outcome use assessed executions; coverage uses eligible execution IDs.

| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 16/75 (21.3%) | 11 (68.8%) | 0 (0.0%) | 5 (31.2%) | 0 (0.0%) | cpu-idle-a77f8b3e4821: 0/0; cpu-keys-60ad2e8680f4: 4/0; cpu-keys-63779fc5954c: 5/0; cpu-keys-9ae8860a1337: 2/0 |
| cavebots | 30/85 (35.3%) | 5 (16.7%) | 25 (83.3%) | 0 (0.0%) | 0 (0.0%) | cpu-click-29b760d76390: 0/5; cpu-click-4a394fc30004: 0/4; cpu-click-511782e89a46: 0/4; cpu-click-8fa558513cf2: 0/1; cpu-click-b2c693d38aa3: 0/2; cpu-click-d4c21339efa9: 0/2; cpu-click-f569cb9f91ba: 0/5; cpu-keys-81cb5401ce80: 5/0; cpu-keys-90b738bb6df7: 0/2 |
| off_line | 0/91 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 16/16 (100.0%) | 3/16 (18.8%) | 0/16 (0.0%) | 0/16 (0.0%) | 0/16 (0.0%) | 0/16 (0.0%) |
| cavebots | 30/30 (100.0%) | 15/30 (50.0%) | 0/30 (0.0%) | 1/30 (3.3%) | 0/30 (0.0%) | 9/30 (30.0%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

A03 outcome labels are inferences; directly reviewed means exact execution and observation references passed validation.

| Game | Directly reviewed | Inferred outcomes | No visual evidence | Unreviewed | Invalid references | Ambiguous references |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 |
| blarglike | 16 | 16 | 0 | 5 | 0 | 5 |
| cavebots | 30 | 30 | 0 | 0 | 0 | 0 |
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
| cavebots | cpu-click-4a394fc30004 | 0.375,0.8 | Error: can't dig here | 4 | 06ee76bc2c2e4eb1809dd0d3112365a9, 25eade181f6c48b5a31813ec2bc609b6, eab7ff691af14663a3cae15e2e00862b, fc23db3ce8f14289881c057859335e7c |
| cavebots | cpu-click-d4c21339efa9 | 0.875,0.625 | Error: can't dig here | 2 | 4fadeb8a2281491eb2882d6b257ab4ff, e8726788e7354b939fab24c0fe212ab1 |
| cavebots | cpu-click-f569cb9f91ba | 0.125,0.2 | Error: can't dig here | 5 | 1a1d513e5c52469db83a792ffe123fb1, 3ec9b467519040f995be23fcb953f773, 7b49a056fa58486a809b4cdc2d7b8632, 8286e27bb9c243d3ac61c9c107f63c38, afe66198d1644da69ac3d457a01c8b62 |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0340 | 0.0405 | 0.0405 | 16 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0001 | 0.0001 | 0.0001 | 16 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0345 | 0.0418 | 0.0418 | 16 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0001 | 0.0001 | 126 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 15 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.8572 | 1.4198 | 1.5309 | 126 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.2105 | 0.8637 | 0.8637 | 15 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 2.0000 | 2.0000 | 126 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0030 | 0.0192 | 126 |
| asteroid_capitalist | Strategic request interval (P09) | 10.2458 | 10.9007 | 10.9007 | 15 |
| asteroid_capitalist | Strategic inference duration (P10) | 6.7361 | 7.1988 | 7.1988 | 15 |
| asteroid_capitalist | Total strategic request duration (P11) | 6.7742 | 7.2329 | 7.2329 | 15 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 114.6582 | 1005.0781 | 1007.8098 | 219 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 102.8259 | 120.0948 | 205.3305 | 126 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 994.4507 | 1006.0945 | 1007.8098 | 93 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 15 | 15 |
| asteroid_capitalist | Delayed `ce8402e4515245f09202a02066f2e626`: 10.901s vs 10.000s | N/A | N/A | P01=0.0361, P02=0.0001, P03=0.0367, P04=0.0000, P05=0.0000, P06=0.9664, P07=0.8637, P08=2.0000, P08_processing_duration=0.0007, P09=10.9007, P10=6.6214, P11=6.6580, P12=114.6582, P12_agent_process=114.6582 | 1 |
| asteroid_capitalist | Delayed `6aedc6499bda4befa81c572616f764da`: 10.792s vs 10.000s | N/A | N/A | P01=0.0376, P02=0.0001, P03=0.0380, P04=0.0000, P05=0.0000, P06=0.8011, P07=0.7532, P08=2.0000, P08_processing_duration=0.0004, P09=10.7918, P10=7.1060, P11=7.1440, P12=953.1837, P12_agent_process=104.4858, P12_ppocr_worker_process=953.1837 | 1 |
| asteroid_capitalist | Delayed `561c3b56408c4868b3aa03e0c697d860`: 10.783s vs 10.000s | N/A | N/A | P01=0.0363, P02=0.0001, P03=0.0369, P04=0.0000, P05=0.0000, P06=0.8612, P07=0.7455, P08=2.0000, P08_processing_duration=0.0008, P09=10.7828, P10=6.7348, P11=6.7716, P12=953.8900, P12_agent_process=104.5861, P12_ppocr_worker_process=953.8900 | 1 |
| asteroid_capitalist | Delayed `a04cf5cc6ac24a6c9a01e982887e9656`: 10.718s vs 10.000s | N/A | N/A | P01=0.0405, P02=0.0001, P03=0.0418, P04=0.0000, P05=0.0000, P06=0.8744, P07=0.6762, P08=2.0000, P08_processing_duration=0.0009, P09=10.7183, P10=6.5687, P11=6.6105, P12=960.3003, P12_agent_process=103.9738, P12_ppocr_worker_process=960.3003 | 1 |
| asteroid_capitalist | Delayed `f01ae52273964122bd63b5b420cb006e`: 10.700s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0001, P03=0.0310, P04=0.0000, P05=0.0000, P06=0.8274, P07=0.6689, P08=2.0000, P08_processing_duration=0.0007, P09=10.7002, P10=7.1230, P11=7.1540, P12=973.9539, P12_agent_process=104.7525, P12_ppocr_worker_process=973.9539 | 1 |
| asteroid_capitalist | Delayed `742336cd817045ddaf3719f438d29688`: 10.608s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0001, P03=0.0290, P04=0.0000, P05=0.0000, P06=0.8107, P07=0.5782, P08=2.0000, P08_processing_duration=0.0003, P09=10.6076, P10=7.0521, P11=7.0811, P12=964.5479, P12_agent_process=102.6283, P12_ppocr_worker_process=964.5479 | 1 |
| asteroid_capitalist | Delayed `f4e335fb4a5e4e0c94fb1db3c869cfd7`: 10.538s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0001, P03=0.0339, P04=0.0000, P05=0.0000, P06=0.6693, P07=0.5033, P08=2.0000, P08_processing_duration=0.0004, P09=10.5380, P10=6.3585, P11=6.3924, P12=956.5631, P12_agent_process=106.1469, P12_ppocr_worker_process=956.5631 | 1 |
| asteroid_capitalist | Delayed `587831c6115e4894904af1d9ea43cff4`: 10.246s vs 10.000s | N/A | N/A | P01=0.0344, P02=0.0001, P03=0.0349, P04=0.0000, P05=0.0000, P06=0.7976, P07=0.2105, P08=2.0000, P08_processing_duration=0.0010, P09=10.2458, P10=7.0765, P11=7.1113, P12=955.8386, P12_agent_process=105.5544, P12_ppocr_worker_process=955.8386 | 1 |
| asteroid_capitalist | Delayed `4f1e6736b0224cefb0573c0428cda0f6`: 10.122s vs 10.000s | N/A | N/A | P01=0.0336, P02=0.0001, P03=0.0341, P04=0.0000, P05=0.0000, P06=0.7926, P07=0.0870, P08=2.0000, P08_processing_duration=0.0008, P09=10.1220, P10=7.1988, P11=7.2329, P12=963.2167, P12_agent_process=105.7104, P12_ppocr_worker_process=963.2167 | 1 |
| asteroid_capitalist | Delayed `2b5cf3254f1e47a8b29ef282a0343c4e`: 10.098s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0001, P03=0.0356, P04=0.0000, P05=0.0000, P06=0.8113, P07=0.0622, P08=2.0000, P08_processing_duration=0.0007, P09=10.0981, P10=7.1771, P11=7.2127, P12=105.1537, P12_agent_process=105.1537 | 1 |
| asteroid_capitalist | Delayed `233dae7d82ba4b1194d05f620867d809`: 10.083s vs 10.000s | N/A | N/A | P01=0.0369, P02=0.0001, P03=0.0375, P04=0.0000, P05=0.0000, P06=0.9409, P07=0.0451, P08=2.0000, P08_processing_duration=0.0008, P09=10.0831, P10=6.5824, P11=6.6200, P12=952.6898, P12_agent_process=113.6884, P12_ppocr_worker_process=952.6898 | 1 |
| asteroid_capitalist | Delayed `f7afe3d8e06c46a1afaf570d5c04dc03`: 10.074s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0001, P03=0.0280, P04=0.0000, P05=0.0000, P06=0.8287, P07=0.0452, P08=2.0000, P08_processing_duration=0.0006, P09=10.0737, P10=7.1058, P11=7.1338, P12=961.6332, P12_agent_process=105.1671, P12_ppocr_worker_process=961.6332 | 1 |
| asteroid_capitalist | Delayed `6a43bc2be87f4be4b8132c2d91beda53`: 10.039s vs 10.000s | N/A | N/A | P01=0.0374, P02=0.0001, P03=0.0381, P04=0.0000, P05=0.0001, P06=0.3010, P07=0.0005, P08=2.0000, P08_processing_duration=0.0004, P09=10.0391, P10=6.7361, P11=6.7742, P12=975.4830, P12_agent_process=100.3880, P12_ppocr_worker_process=975.4830 | 1 |
| asteroid_capitalist | Delayed `41e00c5cea3c4f1db9bee19fa8d35740`: 10.032s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0001, P03=0.0311, P04=0.0000, P06=0.8261, P08=2.0000, P08_processing_duration=0.0004, P09=10.0325, P12=112.0940, P12_agent_process=112.0940 | 1 |
| asteroid_capitalist | Delayed `984f21ed240e49079801318f2211633b`: 10.032s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0001, P03=0.0300, P04=0.0000, P05=0.0000, P06=0.8040, P07=0.0013, P08=2.0000, P08_processing_duration=0.0022, P09=10.0318, P10=6.5661, P11=6.5960, P12=966.8236, P12_agent_process=105.2658, P12_ppocr_worker_process=966.8236 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.1863 | 0.3026 | 0.3026 | 8 |
| blarglike | Strategic prompt construction (P02) | 0.0010 | 0.0019 | 0.0019 | 8 |
| blarglike | Scheduled to inference submission (P03) | 0.1876 | 0.3531 | 0.3531 | 8 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0002 | 0.0014 | 0.0041 | 217 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 3 |
| blarglike | Gameplay callback duration (P06) | 0.2605 | 0.8599 | 0.9609 | 217 |
| blarglike | Event loop scheduling delay (P07) | 26.0337 | 175.7221 | 175.7221 | 7 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 23.0000 | 217 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0031 | 0.0056 | 217 |
| blarglike | Strategic request interval (P09) | 36.3878 | 48.1943 | 48.1943 | 7 |
| blarglike | Strategic inference duration (P10) | 36.0345 | 47.9287 | 47.9287 | 7 |
| blarglike | Total strategic request duration (P11) | 36.3247 | 48.2818 | 48.2818 | 7 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 169.9233 | 1020.9466 | 1028.6213 | 421 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.1673 | 163.0557 | 200.8063 | 217 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 940.8384 | 1024.6876 | 1028.6213 | 204 |
| blarglike | Delayed strategic requests | N/A | N/A | 5 | 5 |
| blarglike | Delayed `0caab4803446465aa972f2fa04a65d19`: 48.194s vs 10.000s | N/A | N/A | P01=0.2633, P02=0.0009, P03=0.2645, P04=0.0014, P05=0.0001, P06=0.1817, P07=26.0337, P08=2.0000, P08_processing_duration=0.0005, P09=48.1943, P10=37.3615, P11=37.6260, P12=921.1590, P12_agent_process=89.4141, P12_ppocr_worker_process=921.1590 | 1 |
| blarglike | Delayed `4dbf498bd5944069bf21589391c30e78`: 45.456s vs 10.000s | N/A | N/A | P01=0.0359, P02=0.0001, P03=0.0367, P04=0.0000, P06=0.1286, P07=175.7221, P08=2.0000, P08_processing_duration=0.0006, P09=45.4562, P10=2.9336, P11=2.9702, P12=965.8875, P12_agent_process=100.7516, P12_ppocr_worker_process=965.8875 | 1 |
| blarglike | Delayed `551965a70e5a4e2a875a8ee69aac676e`: 37.635s vs 10.000s | N/A | N/A | P01=0.2712, P02=0.0019, P03=0.2734, P04=0.0002, P06=0.5141, P07=37.9288, P08=2.0000, P08_processing_duration=0.0009, P09=37.6350, P10=44.3815, P11=44.6550, P12=963.1163, P12_agent_process=100.7009, P12_ppocr_worker_process=963.1163 | 1 |
| blarglike | Delayed `515a5292dac140e0a98819bfeb8cc762`: 36.388s vs 10.000s | N/A | N/A | P01=0.3026, P02=0.0012, P03=0.3531, P04=0.0002, P06=0.5570, P07=0.4503, P08=3.0000, P08_processing_duration=0.0016, P09=36.3878, P10=47.9287, P11=48.2818, P12=943.9433, P12_agent_process=99.5680, P12_ppocr_worker_process=943.9433 | 1 |
| blarglike | Delayed `9d1303443e794cefb421cff7c7b6938f`: 10.741s vs 10.000s | N/A | N/A | P01=0.2820, P02=0.0015, P03=0.2902, P04=0.0017, P05=0.0001, P06=0.0656, P07=0.0000, P08=2.0000, P08_processing_duration=0.0002, P09=10.7412, P10=36.0345, P11=36.3247, P12=1005.8499, P12_agent_process=91.4390, P12_ppocr_worker_process=1005.8499 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.2442 | 0.2791 | 0.2791 | 4 |
| cavebots | Strategic prompt construction (P02) | 0.0020 | 0.0028 | 0.0028 | 4 |
| cavebots | Scheduled to inference submission (P03) | 0.3097 | 0.5799 | 0.5799 | 4 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0013 | 0.0042 | 185 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 3 |
| cavebots | Gameplay callback duration (P06) | 0.1835 | 0.7979 | 0.8844 | 185 |
| cavebots | Event loop scheduling delay (P07) | 36.9588 | 44.2735 | 44.2735 | 3 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 14.0000 | 185 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0039 | 0.0084 | 185 |
| cavebots | Strategic request interval (P09) | 47.2406 | 54.8558 | 54.8558 | 3 |
| cavebots | Strategic inference duration (P10) | 46.9594 | 54.2752 | 54.2752 | 3 |
| cavebots | Total strategic request duration (P11) | 47.2977 | 54.5563 | 54.5563 | 3 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 198.2815 | 970.6270 | 1022.6572 | 354 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 101.8247 | 198.1707 | 200.3850 | 185 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 929.9063 | 989.3655 | 1022.6572 | 169 |
| cavebots | Delayed strategic requests | N/A | N/A | 3 | 3 |
| cavebots | Delayed `8505ddd5fce64f10b4543d4824ff0c0f`: 54.856s vs 10.000s | N/A | N/A | P01=0.2515, P02=0.0028, P03=0.5799, P04=0.0002, P05=0.0000, P06=0.1231, P07=36.9588, P08=2.0000, P08_processing_duration=0.0005, P09=54.8558, P10=33.2101, P11=33.7900, P12=935.4935, P12_agent_process=101.2515, P12_ppocr_worker_process=935.4935 | 1 |
| cavebots | Delayed `d790219b31f64e7f98f72ff6f1c0e959`: 47.241s vs 10.000s | N/A | N/A | P01=0.2791, P02=0.0017, P03=0.2811, P04=0.0003, P05=0.0001, P06=0.5232, P07=0.0011, P08=2.0000, P08_processing_duration=0.0008, P09=47.2406, P10=54.2752, P11=54.5563, P12=939.7519, P12_agent_process=104.2405, P12_ppocr_worker_process=939.7519 | 1 |
| cavebots | Delayed `721666102d524b6c993604588c296685`: 33.450s vs 10.000s | N/A | N/A | P01=0.2369, P02=0.0015, P03=0.2388, P04=0.0000, P06=0.1343, P07=44.2735, P08=2.0000, P08_processing_duration=0.0004, P09=33.4497, P12=988.5001, P12_agent_process=98.8414, P12_ppocr_worker_process=988.5001 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0010 | 0.0010 | 11 |
| off_line | Strategic prompt construction (P02) | 0.0005 | 0.0016 | 0.0016 | 11 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0029 | 0.0029 | 11 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0016 | 313 |
| off_line | Gameplay callback duration (P06) | 0.1170 | 0.2327 | 0.3958 | 313 |
| off_line | Event loop scheduling delay (P07) | 4.4384 | 44.8048 | 44.8048 | 11 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 313 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0010 | 0.0078 | 313 |
| off_line | Strategic request interval (P09) | 9.7363 | 19.0827 | 19.0827 | 10 |
| off_line | Strategic inference duration (P10) | 5.4067 | 19.0810 | 19.0810 | 10 |
| off_line | Total strategic request duration (P11) | 5.4077 | 19.0839 | 19.0839 | 10 |
| off_line | Agent/OCR worker CPU utilization (P12) | 158.9425 | 1028.0986 | 1054.4381 | 607 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.7622 | 156.0845 | 176.8847 | 313 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 1008.7820 | 1033.8748 | 1054.4381 | 294 |
| off_line | Delayed strategic requests | N/A | N/A | 4 | 4 |
| off_line | Delayed `d1333bac160c40c097940258d6c33586`: 19.083s vs 10.000s | N/A | N/A | P01=0.0003, P02=0.0008, P03=0.0014, P04=0.0001, P06=0.1326, P07=0.0048, P08=1.0000, P08_processing_duration=0.0004, P09=19.0827, P10=16.0074, P11=16.0088, P12=1011.2610, P12_agent_process=101.4237, P12_ppocr_worker_process=1011.2610 | 1 |
| off_line | Delayed `79505d1b1c2748089b025ef896970b98`: 16.008s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0001, P03=0.0004, P04=0.0000, P06=0.1200, P07=9.0805, P08=2.0000, P08_processing_duration=0.0002, P09=16.0080, P10=3.7940, P11=3.7944, P12=1016.0149, P12_agent_process=155.8484, P12_ppocr_worker_process=1016.0149 | 1 |
| off_line | Delayed `d163570661ab4aa1a4bda081c9a3573b`: 10.644s vs 10.000s | N/A | N/A | P01=0.0003, P02=0.0001, P03=0.0006, P04=0.0000, P06=0.1825, P07=4.4384, P08=2.0000, P08_processing_duration=0.0004, P09=10.6441, P10=3.5739, P11=3.5744, P12=1023.4132, P12_agent_process=101.1679, P12_ppocr_worker_process=1023.4132 | 1 |
| off_line | Delayed `c302a760cb95492c86e8087f251600ff`: 10.008s vs 10.000s | N/A | N/A | P01=0.0010, P02=0.0016, P03=0.0029, P04=0.0001, P06=0.0795, P07=0.0048, P08=2.0000, P08_processing_duration=0.0006, P09=10.0080, P10=19.0810, P11=19.0839, P12=1012.3307, P12_agent_process=102.8588, P12_ppocr_worker_process=1012.3307 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 101 | 3 | 98 | 8 |
| off_line | 0 | 0 | 0 | 0 |
