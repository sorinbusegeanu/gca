# Gameplay post-mortem analysis

## asteroid_capitalist — v3233-20261222_173547-gcastarter_r01_01_asteroid_capitalist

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

- **start_screen 0.2–100.0s (99.8s):** The episode remained on the title/instructions screen with PLAY visible and no gameplay HUD or transition. Initial left clicks were at normalized (0.2, 0.5), whereas the visible PLAY button is near the center at about (0.5, 0.62); those clicks did not target the button. No further inputs are recorded after 1.4s, so the long remainder is an input-free title-screen interval, not active gameplay. Boundary is approximate from the sampled screenshots.
  - Screenshots: [0.2s](../episodes/v3233-20261222_173547-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.4s](../episodes/v3233-20261222_173547-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg), [0.6s](../episodes/v3233-20261222_173547-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg); actions: left mouse ×2.
  - Cause (confirmed): The three confirmed left-clicks landed at (320, 500) pixels, left of the visible central PLAY button; no subsequent input is recorded..

### Visual summary

No active gameplay, death/restart screen, or post-start menu was observed. The title screen remained unchanged for the episode; the background asteroid movement is ambient. Score stayed at 0. Deterministic metrics: strategic LLM 12 requests, 11 responses, 1 unanswered; mean latency 5.797807611080564s, p95/max 6.136712727951817s. Script execution had 0 validation failures and 0 execution failures; three verified physical left-clicks had no requested/executed discrepancy. Deterministic strategic findings count is 0 and average findings words is null (no findings returned).

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The title screen visibly gives controls (WASD/arrows to move; mouse to aim and shoot) and has a PLAY button near the center (screenshot gga-1:asteroid_capitalist:4). Responses correctly identified this screen and the need to click PLAY, e.g. 7a8f1ca9856645bf804cbf22d2f6bec6 and d28f0665fd4a447dafff640d5e974237.
- **Redundant or stale information:** Responses repeatedly restated the title screen, button location, controls, and objective without incorporating available execution history. The same basic PLAY-button note recurred through 0c83c97a79034788be39b5c369f8af9f, while no strategic scripts were executed and findings count was zero.
- **Incorrect observations:** The repeated claim that prior attempts had not successfully transitioned or were unresolved was consistent with the reviewed screenshots, but descriptions implying previous gameplay attempts or lifecycle recovery are unsupported: no gameplay began, and the only observed executions were left-clicks at normalized (0.2, 0.5), not at the visible PLAY button. In particular, 7a8f1ca9856645bf804cbf22d2f6bec6 says previous attempts failed without submitted execution history; it could not establish what those attempts were. Request IDs such as screenshots 188, 364, 544, 716, 892, 1068, 1248, 1424, 1600, and 1780 were not in reviewed_screenshot_ids and are not visually verified here.
- **Useful knowledge retained across calls:** The core controls and PLAY-button instruction were retained across later responses, including 0c83c97a79034788be39b5c369f8af9f. However, none of those responses adapted to the observed off-target clicks or submitted execution evidence; later responses continued recommending a generic click_play_button.
- **Recommended improvements:** Require responses to ground each state claim in a reviewed screenshot ID and distinguish observed input history from unavailable history. Compare requested/confirmed coordinates to the visible target before declaring a click attempt or failure; when evidence shows an off-target click, recommend a corrected coordinate rather than repeating generic lifecycle advice. Avoid asserting gameplay or recovery history without submitted executions, and collapse unchanged repeated observations into a concise persistent-state note.

## blarglike — v3233-20261222_173547-gcastarter_r01_02_blarglike

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 49 change(s) across Battery: 4 increased and 43 decreased; maximum values changed in 5 reading(s); 48 change(s) overlap verified script executions. Progress attribution: 1 passive, 45 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~1.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~7.0s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~8.6s across 1 interval(s).
- **Approximate state time:** active_gameplay ~91.2s, death_or_restart ~7.0s, start_screen ~1.6s.

### Detected problems

- **start_screen 0.2–1.8s (1.6s):** The title screen explicitly waits for any key before beginning. The next sample shows active gameplay, but the trace does not provide a start-key execution ID in this interval.
  - Screenshots: [0.2s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [1.8s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000036.jpg); actions: ArrowRight, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 69.2–76.2s (7.0s):** At 66.2 the UI shows a restart prompt and battery 0; by 69.2 gameplay has reset. A restart-r action is reported in the trace but is not among the actions listed between these supplied adjacent screenshot samples, so it is not cited as causal evidence here.
  - Screenshots: [69.2s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000001384.jpg), [76.2s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000001524.jpg); actions: ArrowRight ×3.
  - Cause (unknown): not established.
- **no_input_active_gameplay 1.8–10.4s (8.6s):** Active gameplay is visible before and after this input-free interval. Despite no recorded input, battery/score changed from 50/50 and 0 to 47/50 and 1, showing passive game progression; intentional waiting versus missed control is unclear.
  - Screenshots: [1.8s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000036.jpg), [11.4s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000228.jpg), [0.2s](../episodes/v3233-20261222_173547-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg); actions: ArrowRight ×2, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.

### Visual summary

The run began on an explicit start screen, then entered a turn-based dungeon. Early directional actions caused clear player movement and the player reached Floor 2 (score 2), but nutrients stayed at 1 and battery was nearly depleted. A restart screen appeared around 66 seconds, followed by a fresh Floor 1 run. Repeated rightward actions straddled that lifecycle transition, so they cannot be fairly treated as an ineffective uninterrupted sequence. On the second run, directional actions moved the player, but no further objective or score gain is visible by the end. Deterministic metrics: strategic LLM 16 requests, 12 responses, mean latency 8.10105857232702 s, p95 9.905057645053603 s, max 9.905057645053603 s; script validation failures 12, execution failures 0, completed physical steps 83, requested/executed discrepancies 0. Eleven strategic findings were returned (mean 61.72727272727273 words). The action feed confirms physical arrow inputs where listed; the pending battery-up sequence near the end is explicitly unconfirmed and not used to infer effective input.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution f70eae46e2e149c1b4e32012971da6ad falls outside the problem interval
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** 61.7 words across 11 response(s).
- **Useful discoveries:** The trace-backed mechanics were partly useful: arrow inputs do move the player, score rises on Floor 2, and battery is consumed by movement. The observed data supports the general need to seek flowers, batteries, and stairs, though the exact resource interpretation and route should be treated as hypotheses. The late response registered collect_battery_up, but the associated physical execution 913e47cd661043ff9135720ff3629954 remained pending/unconfirmed, so it produced no validated discovery.
- **Redundant or stale information:** Responses repeatedly restated the same objective and resource counts, and many claimed “no actions yet” despite submitted physical-execution histories; examples include response_id af48b4ffcc0047268f45eb81f0b0bfdf and later response_id 0bac21c371cf45d99324303abf05a13a. The claimed player coordinates and nearby-object lists became stale quickly and were sometimes copied forward without reconciling newer positions or battery values.
- **Incorrect observations:** response_id 77b1eb0f723644f09ebfad9e38427c6e said no scripts had been executed, despite the trace showing gameplay inputs. Later responses likewise state “no actions taken yet” even when their submitted histories include completed actions. The title screen in gga-1:blarglike:4 explicitly says “Press Any Key to Begin!”; the first response’s claim that no visible UI exists was unsupported. response_id fd8351c2172643c7a6b824bf7dee9636 describes Floor 2 and battery 3/50 at its source screenshot, but the screenshot’s HUD confirms those values while the previous claims that no effective movement occurred are contradicted by visible player movement and the floor transition.
- **Useful knowledge retained across calls:** The model retained the approximate turn-based, battery-consuming movement and floor-times-nutrients score model across responses, and later responses recognized the restart state and updated battery/score from newer observations. However, it did not consistently integrate those findings with its own previous history: it repeatedly labeled already executed movement as absent or ineffective, and continued to report nutrients as an objective without demonstrating collection.
- **Recommended improvements:** Gate every strategic claim on the exact source screenshot being reviewed, and explicitly mark unavailable/unreviewed request screenshots as unverified. Before emitting “no actions” or “ineffective,” reconcile submitted execution history with deterministic verified steps and adjacent screenshots. Track resources and player position with timestamps, invalidate spatial notes after movement or lifecycle changes, and separate confirmed mechanics from hypotheses. Treat ambient score/resource changes as passive unless matching objective-relevant input evidence exists. Add a lifecycle check so restart/title screens after gameplay are classified as death/restart, and retain explicit pending/unconfirmed input status rather than describing it as executed.

## cavebots — v3233-20261222_173547-gcastarter_r01_03_cavebots

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 5 change(s) overlap verified script executions. Progress attribution: 4 passive, 3 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~6.1s across 1 interval(s).
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~99.8s.

### Detected problems

- **repeating_actions_no_visible_result 48.5–54.6s (6.1s):** Fixed-location left clicks did not produce visible movement or resource gains. The forest-area hint explicitly calls for RMB to move; supplied executions are left clicks, so the mismatch is established, but whether this action was intended to activate that hint is unclear.
  - Screenshots: [50.6s](../episodes/v3233-20261222_173547-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001012.jpg), [55.0s](../episodes/v3233-20261222_173547-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001100.jpg); actions: left mouse ×5.
  - Cause (likely): not established.

### Visual summary

Gameplay begins directly in an active cave with a tutorial overlay; no observed title/start, menu, or death/restart screen in the supplied reviewed samples. The clearest ineffective periods are repeated fixed-point clicks, attempts that triggered explicit “can't dig here”/“Unreachable block” feedback, and prolonged ArrowDown repetition with zero resource gain. Several screenshot view shifts plausibly correlate with directional inputs and are not treated as ineffective. Score increases are passive survival-time progression, and Energy gains are passive regeneration. Deterministic metrics: 12 strategic requests, 10 responses, mean latency 7.807382813596632s, p95 8.735816741012968s, max 8.735816741012968s; 9 script validation failures; 65 completed verified steps, 0 execution failures, 0 requested/executed discrepancies. The pending `e` input has no confirmed physical feedback. Deterministic strategic findings count is 10, mean 71.2 words.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 6f2438eedd2547f68cb1b9f1a9da0 cited
- repeating_actions_no_visible_result: unknown execution df72fbbc6e794fd5b39f9f9cf1ff1cbcdb77 cited
- repeating_actions_no_visible_result: unknown execution 17971d5a3bb14eb48ce939cb3e723f6b cited
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** 71.2 words across 10 response(s).
- **Useful discoveries:** The directly supported reusable discoveries are that the cave begins playable under a tutorial overlay; a forest-area hint says “RMB to move here”; attempts can yield explicit “Error: can't dig here” and “Unreachable block”; Energy regenerates passively; and repeated ArrowDown runs did not visibly obtain resources. The execution trace also establishes requested-versus-confirmed physical inputs and no discrepancies for the completed steps. Cite examples: response 7715c44e118543f9836c61a4341126d9 and response 3d75de0760ab4b7a8c6198b14e85955a.
- **Redundant or stale information:** Later findings repeatedly restated speculative objectives/mechanics (generators, turrets, enemy base, score definition) without new visual confirmation, and repeatedly claimed no scripts were executed despite extensive completed executions. These claims became stale quickly; e.g., response 72f03a847eb64692a1ba4243d04af2e8 and response 55d33a72cd4d4ef0afb0abc7656c013c.
- **Incorrect observations:** The claim that the Core is controlled by ArrowDown or that digging can be inferred from every directional input is not established by the samples. “Error: can't dig here” does not establish the proposed cause of lacking resources or wrong direction. The repeated “no scripts executed yet” statements are contradicted by submitted execution histories. Some request screenshot IDs were not in reviewed_screenshot_ids, so model observations sourced only from those IDs cannot be treated as visually verified. Examples: response ff28ccfabe7247abbb08bd016b42ad36 and response 4ac82e39901e4047b6687976ffd333a4.
- **Useful knowledge retained across calls:** The forest-area RMB hint and passive Energy regeneration recur across later findings, and the zero Iron/Stone status was retained. However, retention was inconsistent: later findings contradicted earlier mechanics, continued speculating, and failed to preserve the explicit failed-dig evidence or the verified execution history. Examples: response e88939389e1d47d78564ecf1ab77b816 and response 4ac82e39901e4047b6687976ffd333a4.
- **Recommended improvements:** Separate visually verified facts from hypotheses, and carry source screenshot IDs with each claim. Do not treat score or Energy changes as action success. Reconcile each recommendation with exact physical feedback; the hint called for RMB while the later trace shows left clicks. Update stale findings after each sample, avoid repeating actions after persistent explicit failure, and never claim no execution occurred when submitted history lists completed IDs. Restrict cause claims to direct evidence; do not infer mechanics, enemy goals, score meaning, or objective requirements from appearance alone.

## off_line — v3233-20261222_173547-gcastarter_r01_04_off_line

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~3.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~6.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~17.6s across 2 interval(s).
- **Approximate state time:** active_gameplay ~89.6s, death_or_restart ~6.8s, start_screen ~3.4s.

### Detected problems

- **start_screen 0.2–3.6s (3.4s):** Episode begins at the title screen; it is exited by a Space press before the next sample.
  - Screenshots: [0.2s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [3.6s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000072.jpg); actions: Space, ArrowDown+ArrowRight ×3, idle.
  - Cause (unknown): not established.
- **death_or_restart 18.0–24.8s (6.8s):** A title/restart screen is visible at 15.0 and 22.0 after prior active gameplay. Space presses are executed around 14.2 and 17.8, but the sampled screen remains the restart screen; later resumption is visible by 24.8. Approximate interval is bounded by the adjacent samples.
  - Screenshots: [18.0s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000360.jpg), [22.0s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000440.jpg), [24.8s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000496.jpg); actions: ArrowRight ×2, idle, ArrowDown+ArrowRight, ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 62.6–71.6s (9.0s):** Trace marks this as input-free, but available screenshot evidence does not establish whether this was active gameplay throughout or intentional waiting; do not count it as confirmed ineffective play. At 72.0 the game is active, with score 6, and Space is subsequently pressed.
  - Screenshots: [72.0s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001440.jpg), [59.8s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001196.jpg), [76.2s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001524.jpg); actions: ArrowLeft ×5, ArrowRight ×3, Space ×2, ArrowUp ×5.
  - Cause (unknown): not established.
- **no_input_active_gameplay 86.0–94.6s (8.6s):** Input-free interval falls between active-gameplay samples; score is 5 at 86.2 and 46 at 94.4, while screenshots show active gameplay. Score accumulation is passive, so this alone does not establish effective action. Intentional waiting cannot be ruled out.
  - Screenshots: [96.4s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001928.jpg), [83.6s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001672.jpg), [99.8s](../episodes/v3233-20261222_173547-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001996.jpg); actions: ArrowDown+ArrowLeft ×4, ArrowRight+ArrowUp ×9, Space ×2, ArrowDown.
  - Cause (unknown): not established.

### Visual summary

The run repeatedly reaches high scores (including 39 and 46) but falls back to low scores and restart screens. Early and late directional segments correspond with clear score/position changes. A repeated ArrowRight stretch around 43.6–49.0 cannot be called resultless because the sampled state includes score and lifecycle changes. Later right/left inputs around 47–56 show weaker evidence of beneficial line-keeping. Trace metrics: strategic LLM made 15 requests, 2 responses, 3 failures and 1 unanswered; reported latency mean 3.0443186144693755 s, p95/max 3.430204325937666 s. Script execution had 139 completed steps, 0 validation failures and 0 execution failures; one listed step is pending/unconfirmed, while aggregate step counts report no unverified steps. No requested-versus-confirmed input discrepancies were reported. Strategic findings count is 0, average findings words null; the two supplied valid responses are not counted as returned findings.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 0052504f4f294be39186b37f75cc811c cited

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The first supplied screenshot visibly states arrow-key movement, score from time on the line, health draining off the green line or on orange squares, and blue squares restoring health. Response b6e3356562454706a7096949f1dd4da7 captured much of this accurately. At screenshot 300, title/restart state and score 3/highscore 39 are directly visible.
- **Redundant or stale information:** Response 1f24f0567dcf4513bb428515b6283df4 repeats the mechanics but says score 34 at an unreviewed screenshot. That request ID was not in reviewed_screenshot_ids, so this score and state cannot be treated as visually verified here. The earlier title-state claim at screenshot 1224 was also outside the reviewed set.
- **Incorrect observations:** Response b6e3356562454706a7096949f1dd4da7 calls screenshot 1224 a title/start screen with Score 6 and Highscore 39, but that screenshot was not among reviewed_screenshot_ids and no supplied visual confirms it. Response 1f24f0567dcf4513bb428515b6283df4 asserts player color/state and “previous recovery attempts unresolved” without submitted execution history; the relevant request screenshot was likewise not reviewed. Do not elevate these into verified findings.
- **Useful knowledge retained across calls:** The later response retained the broad objective of staying on the green line to preserve health and maximize score, as established by the visible instruction text at gga-1:off_line:4. However, findings were not produced in either valid response and the deterministic findings count is 0.
- **Recommended improvements:** Require strategies to cite only request screenshots actually reviewed, and separate visible facts from hypotheses. Carry forward mechanic text from the initial title instructions, but refresh run state and score from each reviewed screenshot rather than stale memory. Include submitted execution history when diagnosing recovery; absent it, label causality unknown. Do not describe score increases as action effectiveness unless specific inputs plausibly explain them; exclude passive accumulation and unrelated animation.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 8.60s | 5.20s | 6.90s | 2 | 0 |
| cavebots | N/A | 4.00s | 4.00s | 1 | 0 |
| off_line | 2.55s | N/A | 2.55s | 15 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 125 | 0 | 0 | 0 | 0 |
| blarglike | 216 | 124 | 232 | 0 | 0 |
| cavebots | 215 | 0 | 389 | 0 | 0 |
| off_line | 375 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments and measurement effectiveness

Percentages by outcome use assessed executions; coverage uses eligible execution IDs.

| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/51 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/59 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/117 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| cavebots | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

A03 outcome labels are inferences; directly reviewed means exact execution and observation references passed validation.

| Game | Directly reviewed | Inferred outcomes | No visual evidence | Unreviewed | Invalid references | Ambiguous references |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0313 | 0.0352 | 0.0352 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0009 | 0.0020 | 0.0020 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0329 | 0.0370 | 0.0370 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0001 | 125 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.6767 | 1.0679 | 1.1829 | 125 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.4735 | 0.6040 | 0.6040 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 2.0000 | 2.0000 | 125 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0004 | 0.0010 | 0.0048 | 125 |
| asteroid_capitalist | Strategic request interval (P09) | 10.5304 | 10.6843 | 10.6843 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 5.8607 | 6.5453 | 6.5453 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 5.8927 | 6.5820 | 6.5820 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 106.1143 | 123.3858 | 207.0698 | 227 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 105.2354 | 126.1469 | 207.0698 | 125 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 107.1393 | 111.1304 | 113.8019 | 102 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 11 | 11 |
| asteroid_capitalist | Delayed `bdd804748b104a53959249b4f8b93cb4`: 10.684s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0007, P03=0.0290, P04=0.0001, P06=0.7083, P08=2.0000, P08_processing_duration=0.0010, P09=10.6843, P12=104.2960, P12_agent_process=119.3224, P12_ppocr_worker_process=104.2960 | 1 |
| asteroid_capitalist | Delayed `2ea5cb463cd2419e95e6ec4b08cbfa5c`: 10.633s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0008, P03=0.0288, P04=0.0000, P05=0.0000, P06=0.7133, P07=0.6040, P08=2.0000, P08_processing_duration=0.0004, P09=10.6329, P10=6.1705, P11=6.1993, P12=106.8121, P12_agent_process=105.3467, P12_ppocr_worker_process=106.8121 | 1 |
| asteroid_capitalist | Delayed `56ca3c10b2e04da0b15b459eb8b053d6`: 10.624s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0009, P03=0.0288, P04=0.0000, P05=0.0000, P06=0.6583, P07=0.5951, P08=2.0000, P08_processing_duration=0.0010, P09=10.6242, P10=5.6752, P11=5.7040, P12=105.9598, P12_agent_process=105.4076, P12_ppocr_worker_process=105.9598 | 1 |
| asteroid_capitalist | Delayed `812f07054680463c9426f88242674c24`: 10.559s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0009, P03=0.0341, P04=0.0000, P05=0.0000, P06=0.6321, P07=0.5246, P08=2.0000, P08_processing_duration=0.0004, P09=10.5589, P10=5.7244, P11=5.7585, P12=105.6804, P12_agent_process=105.9623, P12_ppocr_worker_process=105.6804 | 1 |
| asteroid_capitalist | Delayed `0c83c97a79034788be39b5c369f8af9f`: 10.546s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0007, P03=0.0320, P04=0.0000, P05=0.0000, P06=0.6796, P07=0.5141, P08=2.0000, P08_processing_duration=0.0003, P09=10.5463, P10=5.8607, P11=5.8927, P12=106.1143, P12_agent_process=118.6532, P12_ppocr_worker_process=106.1143 | 1 |
| asteroid_capitalist | Delayed `92174bbbb780458d90e19e71bde2bc80`: 10.530s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0011, P03=0.0305, P04=0.0000, P05=0.0000, P06=0.6857, P07=0.4997, P08=2.0000, P08_processing_duration=0.0010, P09=10.5304, P10=5.6856, P11=5.7160, P12=103.9772, P12_agent_process=116.6596, P12_ppocr_worker_process=103.9772 | 1 |
| asteroid_capitalist | Delayed `d28f0665fd4a447dafff640d5e974237`: 10.511s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0013, P03=0.0370, P04=0.0001, P05=0.0000, P06=0.7245, P07=0.4735, P08=2.0000, P08_processing_duration=0.0003, P09=10.5107, P10=6.4043, P11=6.4414, P12=106.6055, P12_agent_process=105.3117, P12_ppocr_worker_process=106.6055 | 1 |
| asteroid_capitalist | Delayed `f729964bdeff4745834049d198405a36`: 10.447s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0007, P03=0.0305, P04=0.0000, P05=0.0000, P06=0.7249, P07=0.4168, P08=2.0000, P08_processing_duration=0.0005, P09=10.4475, P10=5.7612, P11=5.7918, P12=110.8764, P12_agent_process=122.4686, P12_ppocr_worker_process=110.8764 | 1 |
| asteroid_capitalist | Delayed `047fd0a5ce96454782ff34233690ddaa`: 10.382s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0009, P03=0.0337, P04=0.0000, P05=0.0000, P06=0.6406, P07=0.3481, P08=2.0000, P08_processing_duration=0.0004, P09=10.3820, P10=5.6347, P11=5.6685, P12=106.7830, P12_agent_process=105.5115, P12_ppocr_worker_process=106.7830 | 1 |
| asteroid_capitalist | Delayed `ab646d4ea83440c4adf5f204521ce72e`: 10.184s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0009, P03=0.0345, P04=0.0000, P05=0.0000, P06=0.6315, P07=0.1488, P08=2.0000, P08_processing_duration=0.0004, P09=10.1835, P10=6.4505, P11=6.4851, P12=103.3776, P12_agent_process=105.7856, P12_ppocr_worker_process=103.3776 | 1 |
| asteroid_capitalist | Delayed `79bbe9b13d034e64a2d5a3a3f57d5593`: 10.038s vs 10.000s | N/A | N/A | P01=0.0352, P02=0.0011, P03=0.0368, P04=0.0000, P05=0.0000, P06=0.4072, P07=0.0011, P08=2.0000, P08_processing_duration=0.0002, P09=10.0381, P10=6.5453, P11=6.5820, P12=106.2387, P12_agent_process=104.3075, P12_ppocr_worker_process=106.2387 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0346 | 0.0403 | 0.0403 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0039 | 0.0070 | 0.0070 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0371 | 0.1724 | 0.1724 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0008 | 0.0028 | 216 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 12 |
| blarglike | Gameplay callback duration (P06) | 0.1609 | 0.8269 | 1.0523 | 216 |
| blarglike | Event loop scheduling delay (P07) | 0.0012 | 91.9135 | 91.9135 | 15 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 216 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0026 | 0.0061 | 216 |
| blarglike | Strategic request interval (P09) | 10.0410 | 14.9454 | 14.9454 | 15 |
| blarglike | Strategic inference duration (P10) | 8.8103 | 10.0822 | 10.0822 | 15 |
| blarglike | Total strategic request duration (P11) | 8.8458 | 10.1222 | 10.1222 | 15 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 104.4436 | 122.2740 | 201.8095 | 418 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 102.8749 | 140.1915 | 201.8095 | 216 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 107.4152 | 117.7236 | 125.6475 | 202 |
| blarglike | Delayed strategic requests | N/A | N/A | 13 | 13 |
| blarglike | Delayed `55a19889e76647a09c79e96f66abc85d`: 14.945s vs 10.000s | N/A | N/A | P01=0.0403, P02=0.0011, P03=0.0417, P04=0.0000, P06=0.1581, P07=91.9135, P08=2.0000, P08_processing_duration=0.0006, P09=14.9454, P10=7.7488, P11=7.7905, P12=111.9542, P12_agent_process=129.9821, P12_ppocr_worker_process=111.9542 | 1 |
| blarglike | Delayed `0bac21c371cf45d99324303abf05a13a`: 10.502s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0046, P03=0.0401, P04=0.0005, P05=0.0000, P06=0.5984, P07=0.4614, P08=2.0000, P08_processing_duration=0.0008, P09=10.5018, P10=6.6114, P11=6.6515, P12=104.6391, P12_agent_process=103.8466, P12_ppocr_worker_process=104.6391 | 1 |
| blarglike | Delayed `8b4a65342db043b793d3ef5d07294405`: 10.350s vs 10.000s | N/A | N/A | P01=0.0374, P02=0.0041, P03=0.0418, P04=0.0003, P06=0.5363, P08=3.0000, P08_processing_duration=0.0024, P09=10.3504, P12=116.4415, P12_agent_process=101.8777, P12_ppocr_worker_process=116.4415 | 1 |
| blarglike | Delayed `52f0d248086f46019a4694d4ef3cac19`: 10.175s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0070, P03=0.1724, P04=0.0003, P05=0.0001, P06=0.4014, P07=0.0018, P08=3.0000, P08_processing_duration=0.0009, P09=10.1748, P10=9.2842, P11=9.4566, P12=112.2205, P12_agent_process=111.7113, P12_ppocr_worker_process=112.2205 | 1 |
| blarglike | Delayed `ead40d438f9546c6acc9a37b5d02dfe5`: 10.118s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0051, P03=0.0357, P04=0.0003, P06=0.6122, P07=0.0015, P08=3.0000, P08_processing_duration=0.0015, P09=10.1182, P10=9.1963, P11=9.2320, P12=99.7013, P12_agent_process=103.5704, P12_ppocr_worker_process=99.7013 | 1 |
| blarglike | Delayed `af48b4ffcc0047268f45eb81f0b0bfdf`: 10.071s vs 10.000s | N/A | N/A | P01=0.0354, P02=0.0038, P03=0.0707, P04=0.0003, P05=0.0000, P06=0.0514, P07=0.0000, P08=2.0000, P08_processing_duration=0.0015, P09=10.0713, P10=8.2602, P11=8.3308, P12=107.0348, P12_agent_process=201.4607, P12_ppocr_worker_process=107.0348 | 1 |
| blarglike | Delayed `fd8351c2172643c7a6b824bf7dee9636`: 10.042s vs 10.000s | N/A | N/A | P01=0.0346, P02=0.0049, P03=0.0399, P04=0.0004, P05=0.0000, P06=0.1120, P07=0.0015, P08=2.0000, P08_processing_duration=0.0002, P09=10.0419, P10=10.0822, P11=10.1222, P12=100.7803, P12_agent_process=101.0754, P12_ppocr_worker_process=100.7803 | 1 |
| blarglike | Delayed `d268a403f67841149b4e2f9fd3a90c41`: 10.041s vs 10.000s | N/A | N/A | P01=0.0352, P02=0.0040, P03=0.0395, P04=0.0003, P05=0.0000, P06=0.1297, P07=0.0009, P08=2.0000, P08_processing_duration=0.0015, P09=10.0410, P10=9.2849, P11=9.3245, P12=113.8867, P12_agent_process=101.4892, P12_ppocr_worker_process=113.8867 | 1 |
| blarglike | Delayed `66f755043808430ba7ac941762a7f083`: 10.039s vs 10.000s | N/A | N/A | P01=0.0360, P02=0.0008, P03=0.0372, P04=0.0000, P06=0.0353, P07=0.0021, P08=2.0000, P08_processing_duration=0.0006, P09=10.0395, P10=5.9484, P11=5.9856, P12=110.3429, P12_agent_process=103.7885, P12_ppocr_worker_process=110.3429 | 1 |
| blarglike | Delayed `c8e1a38a228146f4902d634261df1032`: 10.038s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0044, P03=0.0362, P04=0.0003, P05=0.0000, P06=0.6177, P07=0.0012, P08=2.0000, P08_processing_duration=0.0002, P09=10.0376, P10=6.4195, P11=6.4556, P12=105.4666, P12_agent_process=111.9426, P12_ppocr_worker_process=105.4666 | 1 |
| blarglike | Delayed `fb313b04125a4a48b51201fb20ff6bd4`: 10.038s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0039, P03=0.0358, P04=0.0002, P05=0.0000, P06=0.1869, P07=0.0011, P08=2.0000, P08_processing_duration=0.0013, P09=10.0376, P10=6.3142, P11=6.3500, P12=110.3665, P12_agent_process=100.8631, P12_ppocr_worker_process=110.3665 | 1 |
| blarglike | Delayed `70fac4d0aa0e44ad964747a81db832b6`: 10.037s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0036, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.5631, P07=0.0007, P08=3.0000, P08_processing_duration=0.0015, P09=10.0365, P10=8.8103, P11=8.8458, P12=115.6106, P12_agent_process=112.9662, P12_ppocr_worker_process=115.6106 | 1 |
| blarglike | Delayed `3d6bf836ef7f44449d2ea9da90a7ca1f`: 10.036s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0043, P03=0.0355, P04=0.0002, P05=0.0000, P06=0.1529, P07=0.0004, P08=3.0000, P08_processing_duration=0.0012, P09=10.0361, P10=9.0391, P11=9.0745, P12=112.4809, P12_agent_process=200.9425, P12_ppocr_worker_process=112.4809 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0309 | 0.0349 | 0.0349 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0038 | 0.0067 | 0.0067 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0356 | 0.1428 | 0.1428 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0023 | 215 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| cavebots | Gameplay callback duration (P06) | 0.1394 | 0.5185 | 0.8323 | 215 |
| cavebots | Event loop scheduling delay (P07) | 0.0019 | 0.1577 | 0.1577 | 11 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 215 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0017 | 0.0057 | 215 |
| cavebots | Strategic request interval (P09) | 10.0390 | 10.1508 | 10.1508 | 11 |
| cavebots | Strategic inference duration (P10) | 7.6858 | 8.7423 | 8.7423 | 11 |
| cavebots | Total strategic request duration (P11) | 7.7153 | 8.7763 | 8.7763 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 102.9254 | 177.6831 | 230.6903 | 408 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 101.0660 | 196.5596 | 230.6903 | 215 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 108.3935 | 124.3919 | 134.1908 | 193 |
| cavebots | Delayed strategic requests | N/A | N/A | 10 | 10 |
| cavebots | Delayed `72f03a847eb64692a1ba4243d04af2e8`: 10.151s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0035, P03=0.0358, P04=0.0002, P05=0.0000, P06=0.2289, P07=0.1146, P08=2.0000, P08_processing_duration=0.0008, P09=10.1508, P10=7.7439, P11=7.7796, P12=109.8923, P12_agent_process=101.6653, P12_ppocr_worker_process=109.8923 | 1 |
| cavebots | Delayed `4ac82e39901e4047b6687976ffd333a4`: 10.146s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0047, P03=0.1428, P04=0.0002, P05=0.0000, P06=0.1235, P07=0.0030, P08=1.0000, P08_processing_duration=0.0006, P09=10.1464, P10=7.1806, P11=7.3234, P12=113.0138, P12_agent_process=99.1685, P12_ppocr_worker_process=113.0138 | 1 |
| cavebots | Delayed `ff28ccfabe7247abbb08bd016b42ad36`: 10.044s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0034, P03=0.0335, P04=0.0002, P05=0.0000, P06=0.1222, P07=0.0105, P08=3.0000, P08_processing_duration=0.0007, P09=10.0444, P10=8.7121, P11=8.7456, P12=116.6397, P12_agent_process=101.2191, P12_ppocr_worker_process=116.6397 | 1 |
| cavebots | Delayed `459277a777284cbeb6d982494befa42c`: 10.042s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0067, P03=0.0411, P04=0.0003, P06=0.5445, P07=0.0004, P08=2.0000, P08_processing_duration=0.0003, P09=10.0421, P10=7.0628, P11=7.1039, P12=107.9197, P12_agent_process=109.3748, P12_ppocr_worker_process=107.9197 | 1 |
| cavebots | Delayed `3d75de0760ab4b7a8c6198b14e85955a`: 10.040s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0046, P03=0.0363, P04=0.0002, P05=0.0000, P06=0.1174, P07=0.0021, P08=3.0000, P08_processing_duration=0.0008, P09=10.0396, P10=8.5006, P11=8.5368, P12=109.0174, P12_agent_process=102.3545, P12_ppocr_worker_process=109.0174 | 1 |
| cavebots | Delayed `e88939389e1d47d78564ecf1ab77b816`: 10.039s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0043, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.1255, P07=0.0009, P08=2.0000, P08_processing_duration=0.0001, P09=10.0390, P10=7.5524, P11=7.5900, P12=97.8416, P12_agent_process=98.7037, P12_ppocr_worker_process=97.8416 | 1 |
| cavebots | Delayed `e2bb405f427f4fc9a55368d1ba9da038`: 10.037s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0041, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.1259, P07=0.0005, P08=1.0000, P08_processing_duration=0.0003, P09=10.0365, P10=7.7494, P11=7.7848, P12=103.5928, P12_agent_process=102.3648, P12_ppocr_worker_process=103.5928 | 1 |
| cavebots | Delayed `7b5151400e324effac13ba95a5d97a23`: 10.036s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0027, P03=0.0336, P04=0.0004, P05=0.0000, P06=0.1360, P07=0.0019, P08=2.0000, P08_processing_duration=0.0010, P09=10.0359, P10=7.3642, P11=7.3978, P12=119.1937, P12_agent_process=194.8535, P12_ppocr_worker_process=119.1937 | 1 |
| cavebots | Delayed `55d33a72cd4d4ef0afb0abc7656c013c`: 10.036s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0024, P03=0.0340, P04=0.0002, P05=0.0000, P06=0.1272, P07=0.0010, P08=2.0000, P08_processing_duration=0.0006, P09=10.0356, P10=8.7423, P11=8.7763, P12=134.1908, P12_agent_process=100.5132, P12_ppocr_worker_process=134.1908 | 1 |
| cavebots | Delayed `b169d1d1330d4c6eb5a755a742e76450`: 10.032s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0034, P03=0.0296, P04=0.0002, P05=0.0000, P06=0.1323, P07=0.0017, P08=3.0000, P08_processing_duration=0.0007, P09=10.0320, P10=7.6858, P11=7.7153, P12=119.1123, P12_agent_process=99.7346, P12_ppocr_worker_process=119.1123 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0002 | 0.0008 | 0.0008 | 15 |
| off_line | Strategic prompt construction (P02) | 0.0011 | 0.0026 | 0.0026 | 15 |
| off_line | Scheduled to inference submission (P03) | 0.0018 | 0.0036 | 0.0036 | 15 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0007 | 375 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 5 |
| off_line | Gameplay callback duration (P06) | 0.0993 | 0.1903 | 0.2568 | 375 |
| off_line | Event loop scheduling delay (P07) | 1.2414 | 10.9566 | 10.9566 | 15 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 375 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0009 | 0.0039 | 375 |
| off_line | Strategic request interval (P09) | 5.6261 | 15.8710 | 15.8710 | 14 |
| off_line | Strategic inference duration (P10) | 4.0488 | 5.0159 | 5.0159 | 14 |
| off_line | Total strategic request duration (P11) | 4.0509 | 5.0176 | 5.0176 | 14 |
| off_line | Agent/OCR worker CPU utilization (P12) | 101.6051 | 151.4384 | 220.0711 | 726 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.2100 | 153.8444 | 202.3798 | 375 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 106.6708 | 151.0819 | 220.0711 | 351 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `1f24f0567dcf4513bb428515b6283df4`: 15.871s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0009, P03=0.0015, P04=0.0000, P05=0.0000, P06=0.1898, P07=8.8127, P08=2.0000, P08_processing_duration=0.0003, P09=15.8710, P10=2.7768, P11=2.7783, P12=128.6482, P12_agent_process=100.3248, P12_ppocr_worker_process=128.6482 | 1 |
| off_line | Delayed `d6fa526ab6024721839f432c571b4e88`: 11.243s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0007, P03=0.0012, P04=0.0000, P05=0.0000, P06=0.1755, P07=1.2414, P08=2.0000, P08_processing_duration=0.0002, P09=11.2427, P10=2.9410, P11=2.9422, P12=116.5258, P12_agent_process=100.9293, P12_ppocr_worker_process=116.5258 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 66 | 0 | 66 | 0 |
| off_line | 0 | 0 | 0 | 0 |
