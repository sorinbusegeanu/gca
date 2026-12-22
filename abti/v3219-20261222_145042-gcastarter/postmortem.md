# Gameplay post-mortem analysis

## asteroid_capitalist — v3219-20261222_145042-gcastarter_r01_01_asteroid_capitalist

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

- **start_screen 0.2–100.0s (99.8s):** The episode remains on the initial title/start screen throughout. Three confirmed left-click actions did not start gameplay; the cursor location is documented as (320,500) pixels, whereas the visible PLAY button is centered near (800,625) in the supplied 1600x900 screenshot. The long later no-input span is intentional waiting on the unchanged title screen, not active gameplay.
  - Screenshots: [0.2s](../episodes/v3219-20261222_145042-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.4s](../episodes/v3219-20261222_145042-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg), [0.6s](../episodes/v3219-20261222_145042-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg); actions: left mouse ×2.
  - Cause (confirmed): The three executed clicks were sent at (320,500), away from the visible PLAY button in the supplied screenshot; no click targeted the button..

### Visual summary

Only the initial start screen was observed; no gameplay, death/restart screen, or other menu transition occurred. Score stayed at 0.0. Three left clicks were physically confirmed, but gameplay never began. Latency metrics: 10 strategic requests/responses, mean 6.4725250623887405 s, p95 and max 6.90546894504223 s; deterministic execution discrepancies: none, with 3 verified completed steps and 0 failures. Deterministic findings_count is 0 and average_findings_words is null; no strategic findings were returned.

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The initial response correctly identified the PLAY control, movement keys, mouse aim/fire, and kill-based objective (aabceca41b9841479c37c4ff4549c716). The supplied reviewed screenshots independently show the title and PLAY button, and the physical-input trace confirms clicks missed its location.
- **Redundant or stale information:** Responses repeatedly restated the same title-screen controls/objective without incorporating the failed click evidence (2d523fdd2d354ee3bd93c1dba3f66da9, 9bb76558d9a5495696da6e11d90b62b2, 31e7e9bfbc5c4f98a7b2e738a41bae29, c25134bee7db47c6854f40885ddbee08, cbb85fd0d1504e7384346608150a6c31).
- **Incorrect observations:** The later claim that no gameplay actions were attempted yet and the lifecycle was stuck at start (a8cd5fc0a42c4c3fbbd7ed4eae21e385) ignores three confirmed left-click actions. However, its start-screen classification is consistent with the reviewed screenshots; its cited request screenshot 1480 was not among reviewed_screenshot_ids, so it is not independently visually verified here. Subsequent responses likewise repeat the start-screen account (2311fe0f5c5c4b86bf035334d9d8c3f7, 6f740730fe4b4e21b4ef89f7ec93dfbc); request screenshots 1688 and 1904 were not in the reviewed list.
- **Useful knowledge retained across calls:** The control and objective description was carried forward across responses, but no useful operational learning was retained: later responses did not mention that clicks were at (320,500), away from PLAY, and did not adapt the proposed action. No findings were returned (deterministic findings_count 0; average_findings_words null).
- **Recommended improvements:** Pass confirmed physical input coordinates and execution history into each next strategic request, and require a visual-state check after each attempted lifecycle click. Keep observations tied to the actual reviewed screenshot IDs; do not treat unreviewed request screenshots as visual evidence. If the screen is unchanged, recommend clicking the visible PLAY target rather than repeating a click at a fixed off-target coordinate.

## blarglike — v3219-20261222_145042-gcastarter_r01_02_blarglike

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 6 change(s) across Battery: 1 increased and 5 decreased; maximum values changed in 0 reading(s); 6 change(s) overlap verified script executions. Progress attribution: 0 passive, 5 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~1.2s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~7.8s across 1 interval(s).
- **Approximate state time:** active_gameplay ~98.6s, start_screen ~1.2s.

### Detected problems

- **start_screen 0.2–1.4s (1.2s):** Title/start screen visible at the first sample, with “Press Any Key to Begin!”; confirmed ArrowRight inputs were supplied and the next sample shows gameplay. Requested ArrowRight and confirmed physical feedback match.
  - Screenshots: [0.2s](../episodes/v3219-20261222_145042-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [1.4s](../episodes/v3219-20261222_145042-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000028.jpg); actions: ArrowRight, ArrowRight+ArrowUp.
  - Cause (confirmed): The screen explicitly requires a key press to begin, and confirmed ArrowRight inputs preceded the gameplay screen..
- **no_input_active_gameplay 45.6–53.4s (7.8s):** Continued active gameplay with no recorded actions; screen state remains unchanged through gga-1:blarglike:1068. This may be intentional waiting, but there is no visible pause or menu.
  - Screenshots: [45.6s](../episodes/v3219-20261222_145042-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000912.jpg), [53.4s](../episodes/v3219-20261222_145042-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000001068.jpg), [56.8s](../episodes/v3219-20261222_145042-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000001136.jpg); actions: none recorded.
  - Cause (unknown): not established.

### Visual summary

The first screenshot is a genuine start screen, followed by active gameplay. Long input-free periods occurred while gameplay was visible, including a prolonged early period with an unchanged board. Later directional actions moved the player and depleted battery; an explicit wall-collision message appears at gga-1:blarglike:1292. Empty-key actions around 75–80 s do not justify a repetitive-actions-no-result finding by themselves; they may represent waiting, and the board later changes. The run reaches battery 0 and score 1, then a second run is visible by 90.4 s. Requested movement signatures generally match confirmed physical feedback where the trace supplies it; there is one unverified requested step, 85cd452b81c04eeb8dccbfea73408eac, with no confirmed physical input. Deterministic metrics: strategic LLM latency mean 16.2095641612929 s, p95 27.794854609994218 s, max 27.794854609994218 s across 3 responses; 5 requests, 3 responses, 1 failed HTTP 400. Script validation/execution failure counts are zero; 57 completed and 1 unverified step; no requested/executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: unknown execution 99d01f86a53c44bba1d9ec3e053e06d4 cited
- no_input_active_gameplay: execution 3ac870182fe443359bf1937bfd7c1f45 falls outside the problem interval
- other: unknown execution 99d01f86a53c44bba1d9ec3e053e06d4 cited

### Strategic LLM Memory

- **Average findings length:** 70.3 words across 3 response(s).
- **Useful discoveries:** The first response correctly identified the title’s begin prompt and later responses accurately noted active HUD resources and that arrow movement consumes battery. Response 52805c4bf2c9455382d65cdc15d79096 correctly retained the basic navigation objective, but only its cited request screenshots are among the reviewed screenshots, so additional claimed visual verification should be treated cautiously.
- **Redundant or stale information:** Repeated restatement of Battery, Nutrients, Floor, Score, and the same objective across responses adds limited value. The description of idle actions as producing no progress is redundant where direct samples already show an unchanged active board.
- **Incorrect observations:** Response 35678774662e4216b5cf87f4cec9f892 states only idle scripts had run, although the trace records confirmed directional actions before that response. Its position/stairs estimates and the claim that the first score increase occurred during movement are not directly established by the cited response evidence. Response 855a9f944c8b46839252f3eb550234ef gives a specific player position and attributes score change to ArrowRight, though its cited prior response does not establish that causal link. The title screenshot gga-1:blarglike:4 is available and unambiguously a start screen, not gameplay.
- **Useful knowledge retained across calls:** The navigation-and-resource objective was retained from response 35678774662e4216b5cf87f4cec9f892 into response 52805c4bf2c9455382d65cdc15d79096. Later response 855a9f944c8b46839252f3eb550234ef retained score/resource context, but did not demonstrate that its precise location or action attribution was verified.
- **Recommended improvements:** Require each finding to distinguish direct screenshot evidence from inference and cite only screenshots actually reviewed. Do not infer a causal action result from a score/resource change when intervening inputs or samples prevent attribution. Compare requested signatures with confirmed physical feedback before describing an action as executed. Replace generic “idle makes no progress” assertions with bounded screenshot intervals and an explicit distinction between intentional waiting, pause/menu, and active gameplay. Use deterministic latency and discrepancy metrics verbatim.

## cavebots — v3219-20261222_145042-gcastarter_r01_03_cavebots

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 1 passive, 3 action-associated, and 5 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 9 explicit OCR failure-message assessment(s).
- **By message:** Error: can't dig here: 9.
- **By script:** cpu-click-46f0f5839a95: 1; cpu-click-4a394fc30004: 4; cpu-click-b2c693d38aa3: 3; cpu-click-d4c21339efa9: 1.
- **Repeated executions on the same message:** Error: can't dig here / cpu-click-4a394fc30004: 4 distinct executions; Error: can't dig here / cpu-click-b2c693d38aa3: 3 distinct executions; Error: can't dig here / cpu-click-d4c21339efa9: 2 distinct executions.

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** ~1.6s across 1 interval(s).
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~98.2s, menu ~1.6s.

### Detected problems

- **menus 98.4–100.0s (1.6s):** Episode ends on the CaveBots title menu (Play/Settings/Credits); this is not a pregame start screen. Score falls from 89 to 1 with lifecycle transition. No input shown explains the transition.
  - Screenshots: [98.4s](../episodes/v3219-20261222_145042-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000001968.jpg); actions: left mouse.
  - Cause (unknown): not established.

### Visual summary

Gameplay was active from the first screenshot; no initial title screen is sampled. The agent repeatedly clicked unreachable blocks, with explicit error/hint feedback. Camera movement occurred during directional inputs, and energy rose passively while Iron/Stone remained zero. Later clicks at forest targets did not match the displayed “RMB to move here” instruction. Episode ends on a title menu after prior gameplay. Trace metrics: 90/90 script steps completed, zero validation/execution failures or requested/physical discrepancies. Strategic LLM: 4 requests, 2 responses, 1 failed (HTTP 502), 1 unanswered; latency count 2, mean 45.41092684096657 s, p95 48.506946771987714 s, max 48.506946771987714 s. Exactly 2 findings, average 61.5 words. Findings accurately identified unreachable-click errors and later camera movement, but the latter findings retained stale “no digging success” wording despite a sampled diggable hint at screenshot gga-1:cavebots:636. The requested Forest-area clicks were left-clicks, while confirmed physical feedback matched those requested left-button signatures; the hint specified RMB, so the action mismatch is supported.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 6ef9417a3aab4d75968f64f62d68ee0f cited
- repeating_actions_no_visible_result: unknown execution c5cad87d74c1404a9a7d025f57a88573 cited
- no_input_active_gameplay: unknown execution 8f283d4e32b14863a900c2a2bbf1c593 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 61.5 words across 2 response(s).
- **Useful discoveries:** Response 55c66c843b7c4becbc4aad66b545835a correctly summarized energy/iron/stone HUD, unreachable-block errors, and the importance of adjacency. Response 95d00ec3338f4e69a986108f4c05f716 correctly notes that ArrowUp+w moves the camera and the Core leaves the view. Screenshots gga-1:cavebots:636 and gga-1:cavebots:1288 provide actionable hover instructions: LMB to dig a diggable block and RMB to move to Forest area.
- **Redundant or stale information:** The second response repeats the same Core location, objective, and unreachable-click list rather than updating the strategy from later evidence. It claims camera movement leaves the Core off-screen, but does not convert that into a useful recovery action. No successful building or objective progress is shown in the findings or reviewed screenshots.
- **Incorrect observations:** The first response’s claim that there was “no digging success observed” is too broad: screenshot gga-1:cavebots:636 visibly labels a diggable block and instructs LMB, though it does not prove a dig was completed. “Core at ~(0.48,0.53)” is a rough initial-frame estimate, not a reliable later coordinate after camera movement. The requests cite screenshots gga-1:cavebots:36/56 and 628/660/680/712, which are not in reviewed_screenshot_ids; they cannot be treated as independently verified. The second response’s camera claim is supported by available before/after views, but the response itself offers no execution history.
- **Useful knowledge retained across calls:** The second response retained the prior adjacency constraint and correctly added that ArrowUp+w pans the camera, showing partial retention. It did not retain the potentially corrective evidence of an adjacent diggable tile, nor the forest RMB instruction, and no submitted execution history was provided in either response.
- **Recommended improvements:** Require each strategic update to distinguish hover affordance from confirmed action outcome, and record exact screenshot/action evidence. After repeated errors, stop repeating the same target; re-localize the Core after camera motion and target an explicitly labeled diggable adjacent block. When a hover says RMB to move, send right-click rather than another left-click, and compare requested signatures with confirmed physical feedback. Preserve provenance: mark unreviewed request screenshots as unverified; do not promote assumptions (e.g., Core coordinates) to durable memory. Include recent script executions in the next model request and reconcile old findings against new observations before repeating them.

## off_line — v3219-20261222_145042-gcastarter_r01_04_off_line

Duration: 100.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~2.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~21.8s across 5 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~75.2s, death_or_restart ~21.8s, start_screen ~2.8s.

### Detected problems

- **start_screen 0.2–3.0s (2.8s):** Initial title/instructions screen persisted until the start input; Space was requested and confirmed physically, and gameplay appears by the next sample.
  - Screenshots: [0.2s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [3.0s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000060.jpg); actions: Space, ArrowDown+ArrowRight ×3.
  - Cause (confirmed): Initial start screen awaiting Space; the confirmed Space input preceded active gameplay..
- **death_or_restart 11.2–15.4s (4.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [11.2s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000224.jpg), [15.4s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000308.jpg); actions: Space, ArrowUp, ArrowRight+ArrowUp ×3.
  - Cause (unknown): not established.
- **death_or_restart 18.4–20.8s (2.4s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [18.4s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000368.jpg), [20.8s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000416.jpg); actions: Space, ArrowUp ×3.
  - Cause (unknown): not established.
- **death_or_restart 31.8–35.8s (4.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [31.8s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000636.jpg), [35.8s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000716.jpg); actions: Space, ArrowLeft ×3.
  - Cause (unknown): not established.
- **death_or_restart 76.4–80.8s (4.4s):** Title/restart screen follows the active round and is exited by Space.
  - Screenshots: [76.4s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001528.jpg), [80.8s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001616.jpg); actions: Space, ArrowLeft+ArrowUp ×3.
  - Cause (unknown): not established.
- **death_or_restart 84.8–91.6s (6.8s):** Title/restart screen observed after gameplay; the game is subsequently restarted with Space.
  - Screenshots: [84.8s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001696.jpg), [91.6s](../episodes/v3219-20261222_145042-gcastarter_r01_04_off_line_off_line/screenshots/frame-000001832.jpg); actions: ArrowDown+ArrowLeft ×4, Space.
  - Cause (unknown): not established.

### Visual summary

The episode contains an initial title screen, several short rounds, and repeated title/restart screens. Gameplay repeatedly builds score, but the player often appears off the green line and rounds reset. Confirmed execution records show no requested/physical discrepancy in the supplied verified steps; the long idle periods are deliberate empty-input actions. Strategic metrics report 12 requests, 1 response, 1 unanswered, latency mean/p95/max 3.162523528910242 s for the single response, findings_count 0, average_findings_words null. Therefore no strategic findings were returned; the sole response (2e2f3ea2464e45b3863460b070be5453) claimed the player was on the line and that staying there maximizes score, but its requested screenshot gga-1:off_line:1012 was not among reviewed_screenshot_ids, so that claim is not visually verified here. No validation or execution failures and no requested/executed discrepancies were reported. Requested input signatures matched confirmed physical feedback in supplied action observations, including the start Space and repeated movement inputs; idle signatures correctly had no physical input.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: unknown execution 1b64ae817e284010b8f2ee475c4a0117 cited
- no_input_active_gameplay: unknown execution 3c7210b200364c70a7b9f46d5dc9adbc cited
- no_input_active_gameplay: unknown screenshot gga-1:1300 cited
- repeating_actions_no_visible_result: unknown execution 6333941cc61d4651ae043809c91e36f2 cited
- repeating_actions_no_visible_result: unknown execution bda2a1f884fc40bb? cited
- death_or_restart: cited screenshots do not overlap the problem interval
- death_or_restart: cited screenshots do not overlap the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Response 2e2f3ea2464e45b3863460b070be5453 correctly extracted the visible game instructions from the available context: arrow keys move, score measures time spent on the line, green-line contact is important, blue squares increase health, and orange squares rapidly drain health. Its claim that the game was active and score 34 was not verified from supplied reviewed screenshots because requested screenshot gga-1:off_line:1012 is absent from reviewed_screenshot_ids. The response explicitly said no ineffective behavior had yet been observed, but its submitted execution history was empty despite many executions being available by that point.
- **Redundant or stale information:** There was no prior finding/memory to compare against (the response says “None yet”), so no stale prior claims can be identified. Repeating generic mechanics or “Space starts the game” is low-value once the screenshots show repeated starts and resets.
- **Incorrect observations:** The purported observation “Player (black/blue) on green line” and resulting strategy instruction are unsupported by the supplied review set: the requested screenshot was not reviewed, and no execution history was submitted. Do not treat this as an established visual fact. No contradiction is demonstrated because that screenshot is unavailable, so mark it unverified rather than definitively false.
- **Useful knowledge retained across calls:** No subsequent strategic responses are supplied to demonstrate retention. The deterministic metric is findings_count 0 and average_findings_words null; only one valid response was returned from 12 requests, with one unanswered. The response did not contain registered or executed strategic scripts, so no learned behavior was operationally retained in the shown evidence.
- **Recommended improvements:** Require strategic responses to cite only request screenshots that are explicitly available/reviewed, and label unavailable-screenshot observations as unknown. Submit relevant recent execution history so strategic feedback can be compared with actual actions. Replace unsupported generic advice with concise, evidence-linked observations (line/player relation, score change, hazards) and explicitly distinguish instructions inferred from the title screen from directly observed gameplay. Track retention only when a later response repeats or applies a prior finding; none is present here.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 50.20s | 8.00s | 29.10s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 1 |
| off_line | 2.77s | 0.70s | 2.47s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 124 | 0 | 0 | 0 | 0 |
| blarglike | 372 | 0 | 239 | 0 | 0 |
| cavebots | 184 | 0 | 270 | 729 | 729 |
| off_line | 311 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments and measurement effectiveness

Percentages by outcome use assessed executions; coverage uses eligible execution IDs.

| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 13/52 (25.0%) | 4 (30.8%) | 1 (7.7%) | 3 (23.1%) | 5 (38.5%) | cpu-idle-a77f8b3e4821: 0/1; cpu-keys-63779fc5954c: 3/0; cpu-keys-967211a9c368: 1/0; cpu-keys-9ae8860a1337: 0/0 |
| cavebots | 19/85 (22.4%) | 3 (15.8%) | 15 (78.9%) | 0 (0.0%) | 1 (5.3%) | cpu-click-46f0f5839a95: 0/1; cpu-click-4a394fc30004: 0/5; cpu-click-b2c693d38aa3: 0/4; cpu-click-d4c21339efa9: 0/2; cpu-click-f569cb9f91ba: 0/3; cpu-keys-81cb5401ce80: 3/0 |
| off_line | 0/92 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 13/13 (100.0%) | 9/13 (69.2%) | 0/13 (0.0%) | 0/13 (0.0%) | 0/13 (0.0%) | 1/13 (7.7%) |
| cavebots | 19/19 (100.0%) | 14/19 (73.7%) | 0/19 (0.0%) | 1/19 (5.3%) | 0/19 (0.0%) | 6/19 (31.6%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

A03 outcome labels are inferences; directly reviewed means exact execution and observation references passed validation.

| Game | Directly reviewed | Inferred outcomes | Unreviewed | Invalid references | Ambiguous references |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 |
| blarglike | 13 | 13 | 3 | 1 | 3 |
| cavebots | 19 | 19 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, script, execution, physical evidence and A03 outcome.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 1 | 4.80s / 4.80s | 0.60s / 0.60s | 5.40s / 5.40s | uncertain: 5.40s |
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
| cavebots | cpu-click-4a394fc30004 | 0.375,0.8 | Error: can't dig here | 4 | 0ccfbfb43db64647bd9893e7cceb8d6a, 98c03d46279a43babcda2329c7a3805c, daef8915832c4f78ad1cfbd5ac3864a4, ea375d1c6eae4e08b6ce0279e76f9c0a |
| cavebots | cpu-click-b2c693d38aa3 | 0.25,0.6 | Error: can't dig here | 3 | 3f1f9f7bf0134c3fbb07f60ed9f95aed, 618acb3e7cd946c893effc78f15bf1f1, 8bdf36c748a04646941354e7eb31da1b |
| cavebots | cpu-click-d4c21339efa9 | 0.875,0.625 | Error: can't dig here | 2 | 39f178a876914d7ea2827c276b36c590, 9cdb36c2531443b48ac1da172342dc91 |

## Gameplay failure feedback by game

| Game | Detected failure messages | Repeated executions on same message |
|---|---:|---:|
| asteroid_capitalist | 0 | 0 |
| blarglike | 0 | 0 |
| cavebots | 9 | 6 |
| off_line | 0 | 0 |
