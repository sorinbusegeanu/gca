# Gameplay post-mortem analysis

## asteroid_capitalist — v274-20261221_184437-gcastarter_r01_01_asteroid_capitalist

Duration: 300.57s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~13.6s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.2s across 1 interval(s).
- **Approximate state time:** active_gameplay ~286.8s, start_screen ~13.6s.

### Detected problems

- **start_screen 0.2–13.8s (13.6s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v274-20261221_184437-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [13.8s](../episodes/v274-20261221_184437-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000276.jpg); actions: left mouse ×3, s + left mouse ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 192.0–194.2s (2.2s):** Trace shows a no-input interval, but the available adjacent reviewed gameplay samples do not establish that gameplay remained active throughout or that the gap was ineffective. Treat as possible intentional waiting, not a confirmed problem.
  - Screenshots: [195.0s](../episodes/v274-20261221_184437-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000003900.jpg), [181.2s](../episodes/v274-20261221_184437-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000003624.jpg), [207.6s](../episodes/v274-20261221_184437-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000004152.jpg); actions: a + left mouse, w + left mouse ×5, left mouse ×5, idle ×5, s + left mouse ×5, ArrowLeft+a ×5, ArrowLeft+s ×3.
  - Cause (unknown): not established.

### Visual summary

The first reviewed image is the title/start screen, followed by active gameplay and three clearly visible in-game score/life resets. Gameplay repeatedly generated score, including a sustained late period with score rising from $150 to $720, so repeated firing there was not ineffective. No visible menu or explicit death overlay appears in the reviewed samples. Deterministic metrics: 29/29 strategic requests responded; mean latency 5.6911706589804645s, p95 8.480014869011939s, max 8.911882083979435s. Script validation failures: 27; execution failures: 0; step counts: 625 completed, 1 mismatch; discrepancies list empty. Many rejected script IDs correspond to candidate actions, but confirmed sampled physical input feedback demonstrates requested/physical agreement for the listed verified steps; one restart click execution 7e4e8cc22c144aabb97e8ee088acbd4a is marked mismatch and 68e9df50579f4c14bc50613e90a6f131 remains pending/unconfirmed. Strategic findings count is 29, average 60.206896551724135 words.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 8bbc99837c874a758274baf7dffcadd5 cited
- repeating_actions_no_visible_result: unknown execution 4044157243934c08b750909de753e cited
- death_or_restart: unknown execution 20077e11876f4fa9a3b2b50753e8bb6c cited
- death_or_restart: execution 772e71420b4e4ab1989763a4a14e63bf falls outside the problem interval
- repeating_actions_no_visible_result: unknown execution 2ce2896f2c4c4d5386717b4b19ed0bc3 cited

### Strategic LLM Memory

- **Average findings length:** 60.2 words across 29 response(s).
- **Useful discoveries:** The title screen explicitly gives the controls: WASD or arrows move; mouse aims and shoots (gga-1:asteroid_capitalist:4). Repeated firing at fixed points can score, but outcome depends on direction and wave state: the long late firing interval increased score from 150 to 720, contradicting any blanket inference that repeated fire was fruitless. Screenshots show several score/life resets that should be treated as run resets, not menus.
- **Redundant or stale information:** Many response memories repeatedly restated the same controls, enemy directions, score-per-kill hypothesis, and advice to target the right/upper-right. Request screenshot IDs often reference unreviewed frames; these cannot serve as visual verification. Persistent notes about a specific successful aim direction become stale as ship/enemy layouts change across screenshots.
- **Incorrect observations:** Response 92877806ec6e427294fab0741ee49c4d states a reset at 90s, consistent with the reviewed score reset, but directional judgments remain unverified where their request frames are absent from reviewed_screenshot_ids. Response 03105385ad634007b7010f5f243e8e33 claims aim-left-fire-hold was best based on scores in its unreviewed window; this is not independently verifiable here. The traces' requested signatures are mostly stationary LMB holds without mouse position, so claims of specific aim targets or player movement based on script names are not warranted unless supported by a reviewed image or confirmed physical input record.
- **Useful knowledge retained across calls:** Some useful knowledge persisted: later responses continued to identify mouse-held firing as effective and noted direction-sensitive outcomes (e.g. 656228e930c847dd90a962516bf8f8e4, e5240378ab0746558a7f4765a2b37779). However, the repeated controls and rightward-targeting advice continued despite the game’s shifting state, and purported best-direction conclusions were sometimes drawn from unreviewed screenshots.
- **Recommended improvements:** Anchor memories to reviewed screenshot IDs and separate directly observed facts from hypotheses. Before labeling a repeated action ineffective, compare adjacent score/objective/player/lifecycle samples and never infer no result from sparse samples across unobserved periods. Avoid attributing movement or target direction from a script name when the confirmed physical input lacks mouse position or the signature differs. Preserve only general controls and robust evidence; mark directional tactics as time-local hypotheses with their evidence window. Report 29 findings and the deterministic mean/p95/max exactly.

## blarglike — v274-20261221_184437-gcastarter_r01_02_blarglike

Duration: 396.46s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~15.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~83.6s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~297.7s, death_or_restart ~83.6s, start_screen ~15.0s.

### Detected problems

- **start_screen 0.2–15.2s (15.0s):** The first screenshot is the title screen prompting for any key. Although ArrowRight was executed near the start, the next reviewed sample at 15.2 s is already active gameplay, so the unresolved start/title interval is bounded by those samples.
  - Screenshots: [0.2s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [15.2s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000304.jpg); actions: ArrowDown+ArrowRight, idle ×2, ArrowDown+ArrowLeft ×2.
  - Cause (unknown): not established.
- **death_or_restart 40.6–55.8s (15.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [40.6s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000812.jpg), [55.8s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000001116.jpg); actions: ArrowDown ×3, ArrowRight ×2.
  - Cause (unknown): not established.
- **death_or_restart 106.4–121.6s (15.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [106.4s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000002128.jpg), [121.6s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000002432.jpg); actions: ArrowDown, ArrowLeft ×4.
  - Cause (unknown): not established.
- **death_or_restart 159.0–187.0s (28.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [159.0s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000003180.jpg), [171.8s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000003436.jpg), [187.0s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000003740.jpg); actions: ArrowRight ×2, ArrowDown, ArrowLeft ×2.
  - Cause (unknown): not established.
- **death_or_restart 237.2–262.4s (25.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [237.2s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000004744.jpg), [249.8s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000004996.jpg), [262.4s](../episodes/v274-20261221_184437-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000005248.jpg); actions: ArrowDown ×2, ArrowLeft ×2, ArrowUp.
  - Cause (unknown): not established.

### Visual summary

The sampled episode starts on a title screen, then contains repeated floor-1 runs that drain battery to zero and display MISSION SUCCESS. Movement and pickups visibly occur, so long repeated-input periods should not be called no-result merely because they fail to reach stairs. One later run reaches floor 2 by 274.8 s, demonstrating objective progress. No menus or pauses are visible. Deterministic trace reports 17 validation failures, 1 mismatch, 461 completed steps, 0 execution failures; strategic latency is mean 5.287425456825515 s, p95 8.386024835053831 s, max 8.733381357975304 s. It reports 29 findings with average 80.13793103448276 words. Requested-vs-physical evidence includes a confirmed mismatch for restart-r-04d3c182e20c: requested 100 ms, actual hold 0 ms; and several verified empty-key steps in nav-right-down-4, so requested movement was not physically confirmed for those steps.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 6f9ea544ebf24ccda9a3b013e3f9aa355 cited
- death_or_restart: unknown execution 0643303cd9f248c1975ddabe08f211ba cited
- death_or_restart: unknown execution 43e063f5ee1a42aa8cbb5f6626d8489d cited
- death_or_restart: unknown execution c74d29e9843e458b8a8b2957b46915c1 cited
- death_or_restart: unknown execution 570530819e8547239bbc47ebf3d52cbc cited
- no_input_active_gameplay: unknown execution d0007c461e3d496089d23db6fa8eae1 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 80.1 words across 29 response(s).
- **Useful discoveries:** Responses correctly identify the core loop and several mechanics: battery depletion ends runs; R can restart; orange pickups restore battery; floor/score changed on reaching floor 2. These are supported by visible samples such as gga-1:blarglike:1620, 5496 and the recorded chronology (e.g. response_id 6e2e06da6eac47c3acc50c6cc7934263, 54f62db8dbc54f16bde385fd45142ba6). Deterministic metrics show 29 findings, averaging 80.13793103448276 words; latency values are retained exactly in overall summary.
- **Redundant or stale information:** The findings repeatedly restate battery cost, stairs color, restart, and the same recommendation to reach stairs; this repetition did not consistently adapt to later screenshots. A number of recommendations remain stale after a run has visibly ended. The exact sequence of 17 rejected script IDs is supplied, but these do not by themselves prove gameplay failure causes.
- **Incorrect observations:** Multiple strategic notes assert the player was adjacent to stairs, that a particular route moved away from stairs, or that a route produced no pixel changes; the reviewed set does not include many of the screenshots cited by those notes, so these statements cannot be independently visually verified here. response_id e6ee8d67d0794659960fe48459db7e6d calls a battery-zero MISSION SUCCESS screen “game ended” and appropriately follows with restart; it should not be conflated with a title menu. response_id 54f62db8dbc54f16bde385fd45142ba6 identifies floor 2, but that response is tied to a screenshot not in the reviewed set; the reviewed screenshot gga-1:blarglike:5496 independently confirms floor 2.
- **Useful knowledge retained across calls:** Later responses retained battery depletion, restart, and the stair objective, but retained overbroad directional assumptions: after repeatedly recommending down/right, response_id d8b1ef3a25264b13b425a782dc3965f9 switches to up-left after an asserted no-progress right/down attempt. The verified physical trace supports distinguishing requested signatures from actual feedback: one nav-right-down-4 step requested no keys and had confirmed_physical_inputs null; this cautions against treating a completed script container as confirmation that every requested key was delivered.
- **Recommended improvements:** Prompt the model to use only screenshots actually submitted/reviewed for visual claims, and distinguish direct visual state from inferred map geometry or unverified earlier observations. Track each run/lifecycle explicitly; stop recommending movement after battery 0 until restart is visually confirmed. Evaluate repeated actions against score, objective, player position and lifecycle, not pixel-change claims. Retain an action-result ledger that compares requested key signatures with confirmed physical input and records missing/empty-key steps. Consolidate repeated mechanics into concise memory and refresh route recommendations from each current screenshot instead of carrying stale direction assumptions.

## cavebots — v274-20261221_184437-gcastarter_r01_03_cavebots

Duration: 311.60s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** ~26.0s across 1 interval(s).
- **Time stuck in menus:** ~65.6s across 1 interval(s).
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~219.8s, death_or_restart ~26.0s, menu ~65.6s.

### Detected problems

- **death_or_restart 208.2–234.2s (26.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [208.2s](../episodes/v274-20261221_184437-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000004164.jpg), [221.2s](../episodes/v274-20261221_184437-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000004424.jpg), [234.2s](../episodes/v274-20261221_184437-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000004684.jpg); actions: w + left mouse ×3, left mouse ×2.
  - Cause (unknown): not established.
- **menus 234.2–299.8s (65.6s):** Sampled screenshots remained in the menu state.
  - Screenshots: [234.2s](../episodes/v274-20261221_184437-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000004684.jpg), [248.0s](../episodes/v274-20261221_184437-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000004960.jpg), [261.2s](../episodes/v274-20261221_184437-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000005224.jpg); actions: left mouse ×5.
  - Cause (unknown): not established.

### Visual summary

The first active run had some camera/Core movement and one confirmed Stone gain, but no sustained economy or defenses; it ended in defeat after 3:19. The score plateaued at 198 through the long defeat/menu interval. After repeated credits/settings navigation, Play restarted a short run near the episode end. Deterministic metrics: 29 strategic requests and 29 responses, mean latency 4.912340057166775 s, p95 6.223972006002441 s, max 6.442966987960972 s; 7 validation failures, 0 execution failures, and 695 completed verified steps with 0 mismatches. Requested-vs-confirmed physical input discrepancies: none reported. Many tool-level click/dig actions did execute, but their target effectiveness was poor; requested signatures alone do not establish that the intended game control was activated.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution b0d34c843a994d53a6cd9fb3c6702d6d cited
- repeating_actions_no_visible_result: unknown execution 48db8859754d46a4bb4e0a00ebe8f089 cited
- repeating_actions_no_visible_result: unknown execution 251430237f8f4fbfb8e2db74be6b2d5d cited
- death_or_restart: unknown execution 3dd37559c35843f0a153498bca1b1194 cited
- menus: unknown execution 38a84b432cb14f7fadd80e1247e46c63 cited
- menus: unknown execution 3666791a0df84c2db238a6d9c310ee27 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 81.4 words across 29 response(s).
- **Useful discoveries:** Early screenshots establish the core mechanics: left-clicking unreachable terrain yields an explicit error, right-clicking forest shows an RMB-to-move hint, and the first run gained one Stone. These provide grounded navigation/digging facts (response_ids 8d5ce37325404d9abd68147db9039c50, 121a4414ec7644ee8becb06693708c6d). The menu geometry was finally corrected: Credits OK is at the bottom (about y=0.87), while y=0.65 clicks affect settings; a precise click returned to the main menu (3e4b29d5137140d091ffc1d090545dbf, cdf458aeaf1a4512a201b57fcd336300).
- **Redundant or stale information:** The repeated carry-forward of the same Core/tunnel, unreachable-dig, and build-generator advice across many responses became stale once the camera/Core moved and screenshots still showed no economy. The repeated assertion to click OK at y=0.65 was contradicted by the settings page; later responses corrected it (6202918b24bb4b5d92bc01c7b37773cf, 3e4b29d5137140d091ffc1d090545dbf).
- **Incorrect observations:** Some findings overclaimed success from pixel change or action labels: the screenshots show Core movement and terrain/errors, but do not validate successful generator construction or consistently successful digging. The claim that the first defeat occurred around 199.6 seconds is supported by the supplied defeat trace context and score plateau, while the reviewed screenshot only bounds it between active gameplay at 195.4 and defeat at 208.2 (dae98e9c3c2f4691acc1bee4810897cb). The 5484 screenshot is settings, not proof that a credits-dismissal action reached the main menu; likewise the 4684 credits screenshot contradicts earlier claims of an already-cleared credits screen (a40ffdf76d78448592d358b3be081b74, 6202918b24bb4b5d92bc01c7b37773cf).
- **Useful knowledge retained across calls:** The later memory eventually retained the precise Credits OK coordinate and recognized that y=0.65 clicks hit settings controls; the next response correctly described the return to the menu and recommended the Play control (3e4b29d5137140d091ffc1d090545dbf, cdf458aeaf1a4512a201b57fcd336300). The observation that repeated digging lacked resource gains also appears later, although the advice did not reliably adapt to visible Core position.
- **Recommended improvements:** Anchor each finding to reviewed screenshots and distinguish direct visual evidence from pixel-change heuristics and inferred game mechanics. Carry forward compact confirmed facts (e.g. exact UI coordinates and visible error text), invalidate stale target coordinates after camera/Core movement, and require a new screenshot after each lifecycle action before declaring success. Treat execution_count and confirmed input as evidence of delivery only, not proof of in-game effect. Report deterministic findings_count=29 and average_findings_words=81.44827586206897 rather than estimating.

## off_line — v274-20261221_184437-gcastarter_r01_04_off_line

Duration: 300.38s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~14.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~25.8s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~260.2s, death_or_restart ~25.8s, start_screen ~14.2s.

### Detected problems

- **start_screen 0.2–14.4s (14.2s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v274-20261221_184437-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [14.4s](../episodes/v274-20261221_184437-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000288.jpg); actions: Space ×2, ArrowLeft+ArrowUp, ArrowDown ×2.
  - Cause (unknown): not established.
- **death_or_restart 105.4–118.4s (13.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [105.4s](../episodes/v274-20261221_184437-gcastarter_r01_04_off_line_off_line/screenshots/frame-000002108.jpg), [118.4s](../episodes/v274-20261221_184437-gcastarter_r01_04_off_line_off_line/screenshots/frame-000002368.jpg); actions: ArrowDown ×2, ArrowLeft+Space, ArrowDown+Space ×2.
  - Cause (unknown): not established.
- **death_or_restart 222.4–235.2s (12.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [222.4s](../episodes/v274-20261221_184437-gcastarter_r01_04_off_line_off_line/screenshots/frame-000004448.jpg), [235.2s](../episodes/v274-20261221_184437-gcastarter_r01_04_off_line_off_line/screenshots/frame-000004704.jpg); actions: ArrowRight+Space ×5.
  - Cause (unknown): not established.

### Visual summary

The episode begins on the title screen, then enters gameplay and repeatedly accumulates score before losing it and restarting. The clearest extended ineffective periods are the later movement-plus-Space sequences: the player moves, but sampled score stays at zero. Deterministic metrics report 29 strategic LLM requests, 0 responses, 0 findings, and null latency statistics (no responses to measure). All 747 script steps are completed; there are no validation or execution failures and no requested/executed discrepancies. Requested key signatures generally match confirmed physical-input feedback; idle steps have no confirmed physical keys. The 3 flagged no-input intervals cannot be confirmed as active gameplay from the supplied sampled screenshots, so they are not reported as no-input gameplay problems. No strategic findings were returned; average findings words is null.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 499bbce3f7484d83a88b6b7cda cited
- repeating_actions_no_visible_result: unknown execution 16ea1bfb405d cited
- repeating_actions_no_visible_result: unknown execution b61aef8067fa4e cited
- repeating_actions_no_visible_result: unknown execution 0efe7815dd4842fb cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Screenshots reveal the game’s direct objective and hazards: score is time spent on the green line, blue squares increase health, and orange squares rapidly drain it. The player visibly leaves the line during later zero-score spans, supporting likely ineffective score-focused movement. These observations are grounded in the supplied reviewed screenshots.
- **Redundant or stale information:** The long action trace and repeated-action candidate list are redundant as independent proof of failure; score samples and the reviewed screenshots are needed to judge results. The deterministic latency fields are null, so no latency estimate should be substituted.
- **Incorrect observations:** No strategic LLM findings or responses were returned, so there are no prior model interpretations to verify or label incorrect. Do not claim visual confirmation for screenshots outside the reviewed screenshot ID list.
- **Useful knowledge retained across calls:** No findings were returned (deterministic findings_count 0; average_findings_words null), so there is no evidence that useful observations were retained into subsequent responses. The supplied strategic-response history is empty.
- **Recommended improvements:** Return concise, trace-grounded findings that distinguish score failure from all-effects failure: repeated actions can move the player while failing to score. For no-input intervals, require an available reviewed screenshot showing active gameplay and bound durations to adjacent samples; do not infer active play solely from the trace. Compare requested signatures with confirmed physical inputs, and preserve null latency metrics when response_count is zero.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 1.60s | 1.40s | 1.45s | 4 | 5 |
| blarglike | 2.60s | 4.40s | 3.80s | 3 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | N/A | N/A | N/A | 0 | 657 |
