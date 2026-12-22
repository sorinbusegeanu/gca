# Gameplay post-mortem analysis

## asteroid_capitalist — v3228-20261222_170008-gcastarter_r01_01_asteroid_capitalist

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

- **start_screen 0.2–50.0s (49.8s):** The title screen remained after three confirmed left-click actions at the normalized position [0.2, 0.5] (physical [320,500]); the visible PLAY button is centered elsewhere. No score or lifecycle change occurred. Requested click signatures match confirmed physical left-button input, but the click location does not target the visible PLAY button. Subsequent 1.4–50.0 s is input-free while the title screen remains; this is waiting on the start screen, not inactive gameplay.
  - Screenshots: [0.2s](../episodes/v3228-20261222_170008-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.4s](../episodes/v3228-20261222_170008-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg), [0.6s](../episodes/v3228-20261222_170008-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg); actions: left mouse ×2.
  - Cause (confirmed): The clicks were physically delivered at [320,500], well left of the visible PLAY button; the button was not activated..

### Visual summary

No active gameplay, death/restart screen, or menu transition is visible. Three verified left-click actions failed to start the game, followed by 48.6 seconds with no input while still on the title screen. Deterministic metrics: 6 strategic requests, 5 responses, 1 unanswered; response latency mean 3.8507722101872788 s, p95/max 5.939712786930613 s. Script validation/execution failures and requested-versus-physical discrepancies are all zero. Strategic findings count is 0 and average findings words is null.

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The title screen clearly shows PLAY and says movement uses WASD/arrows while aiming/shooting uses the mouse. Response 72f53caabbe448c39fec4cd7f905e966 captures these controls. The verified physical click position and the screenshots together establish why the three attempts did not start gameplay.
- **Redundant or stale information:** Repeatedly restating the same start-screen instructions and no-attempt assessment in responses 4e26c2ba2f8d44cfab2700c0c8969633, 5b8536c94e774cb7883cfd30f46854bf, 88f54410c686403e806b13ffcbcdfb5a, and 3700ea225c884bb4b8c9de1c3a5fd993 added no new findings. Several later source screenshot IDs (224, 364, 564, 744) are absent from reviewed_screenshot_ids, so their appearance cannot be independently verified here.
- **Incorrect observations:** The later responses continued to say no gameplay attempts had been made and the game was still at the start/menu screen, despite three executed left-clicks. This confuses attempted gameplay input with successful entry. The start/menu classification itself is consistent with the available screenshots; the claim that no attempts occurred is not.
- **Useful knowledge retained across calls:** The start-screen controls and PLAY objective persisted across responses, but the later responses did not use the execution history to diagnose that clicks landed at [320,500], away from PLAY. No findings were returned (deterministic findings_count 0; average_findings_words null).
- **Recommended improvements:** Provide the latest reviewed screenshot and recent execution history to each strategic request; explicitly compare click coordinates with visible button bounds; distinguish an attempted input from successful gameplay entry; and avoid carrying forward stale claims such as “no attempts” when execution evidence exists. Do not treat ambient asteroid movement as player progress or infer that an off-target click caused a specific UI failure without the visible geometry and physical-input trace.

## blarglike — v3228-20261222_170008-gcastarter_r01_02_blarglike

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 20 change(s) across Battery: 6 increased and 14 decreased; maximum values changed in 0 reading(s); 20 change(s) overlap verified script executions. Progress attribution: 0 passive, 19 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~1.0s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~13.0s across 1 interval(s).
- **Approximate state time:** active_gameplay ~39.6s, start_screen ~1.0s.

### Detected problems

- **start_screen 0.2–1.2s (1.0s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v3228-20261222_170008-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [1.2s](../episodes/v3228-20261222_170008-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000024.jpg); actions: ArrowRight, ArrowRight+ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 37.0–50.0s (13.0s):** Long input-free period while gameplay is visibly active at 36.6–36.8 s; the later 47.2 s sample is again active with score reset. The intervening lifecycle is not sampled, so the interval may include unobserved death/restart or intentional waiting; it cannot be labeled solely as inactivity.
  - Screenshots: [36.6s](../episodes/v3228-20261222_170008-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000732.jpg), [35.6s](../episodes/v3228-20261222_170008-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000712.jpg), [34.6s](../episodes/v3228-20261222_170008-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000692.jpg); actions: idle ×4, ArrowDown+ArrowLeft ×5, ArrowRight ×10, ArrowRight+ArrowUp ×7, ArrowUp ×5, r.
  - Cause (unknown): not established.

### Visual summary

The trace reports 58 completed steps, zero validation/execution failures, no requested-versus-confirmed discrepancies, and zero strategic LLM requests/findings (average findings words unavailable). Requested keys are confirmed physically, but most input chunks do not yield clear objective progress. The visible run gains one score point by 16.2 s, then a floor/score increment by 27.4 s; the screenshots do not tie the first point to input. Battery declines to zero by 32.4 s, while score/high-score updates are passive. At 47.2 s a new run is active, but the omitted lifecycle between samples prevents attributing the restart or identifying a death screen with confidence.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 60794219129441b698e175457b05f2 cited
- no_input_active_gameplay: unknown execution 3f464ee1680047b7ad790611087152c6 cited
- repeating_actions_no_visible_result: unknown execution fa1cad333cd44bc691f8da621fcc9c77 cited
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** No strategic findings or responses were returned (deterministic findings_count 0; average_findings_words null). Supplied screenshot evidence does establish the title prompt, active-game HUD, and later mission-success/restart affordance in screenshots that were reviewed; no action-to-cause inference follows from those alone.
- **Redundant or stale information:** No prior memory or subsequent strategic responses were supplied to compare. The many repeated OCR observations of static HUD text do not add distinct evidence beyond confirming active gameplay.
- **Incorrect observations:** No strategic-model observations were returned, so none can be identified as incorrect. The OCR text “You have reached an exit!” at screenshot gga-1:blarglike:548 coincides with a floor/score increase, but does not establish which exact input caused it.
- **Useful knowledge retained across calls:** There were no findings to retain or compare across responses. Deterministic trace shows physical key confirmation with no discrepancies; this is execution evidence, not proof of objective success.
- **Recommended improvements:** Use a death_or_restart label when a reviewed screenshot explicitly shows a restart/title screen after gameplay; distinguish that from an unseen lifecycle between sparse samples. Tie action_correlated_change to visible, objective-relevant deltas and the exact inputs in the immediately preceding interval. Treat score/high-score/battery changes as passive unless directly supported by input evidence, and describe long input-free spans with uncertainty when intervening lifecycle samples are missing.

## cavebots — v3228-20261222_170008-gcastarter_r01_03_cavebots

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 4 change(s) across Energy: 4 increased and 0 decreased; maximum values changed in 0 reading(s); 3 change(s) overlap verified script executions. Progress attribution: 1 passive, 2 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~15.7s across 1 interval(s).
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~49.8s.

### Detected problems

- **repeating_actions_no_visible_result 23.6–39.3s (15.7s):** Repeated ArrowLeft inputs first shift the viewport, then later samples show little/no additional objective-relevant change. Any scrolling is camera movement, not digging or resource progress; intended gameplay outcome of scrolling is unclear.
  - Screenshots: [22.4s](../episodes/v3228-20261222_170008-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000448.jpg), [24.0s](../episodes/v3228-20261222_170008-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000480.jpg), [26.8s](../episodes/v3228-20261222_170008-gcastarter_r01_03_cavebots_cavebots/screenshots/frame-000000536.jpg); actions: ArrowLeft ×15.
  - Cause (likely): not established.

### Visual summary

Gameplay is active throughout the reviewed samples; no title, restart, death, or menu state is visible. The initial tutorial scene already contains a developed cave corridor and Core, contradicting the notion that no active gameplay had begun. Repeated clicks mostly target unreachable/non-diggable blocks, producing explicit failure feedback and no resource gains. Camera scrolling changes the view but does not establish game progress. Score samples rise over time, but are not attributed to inputs. Strategic metrics are 6 requests, 6 responses, 0 failures, with exact mean latency 8.40302762266947 s, p95 10.561206605052575 s, and max 10.561206605052575 s; 6 findings, mean 68.5 words. Execution metrics report 14 validation failures/rejected scripts, 46 completed steps, and 1 unverified step; no execution failures and no requested/executed discrepancies. Most click and movement inputs were physically confirmed, including correct normalized-to-pixel positions. Strategic responses repeatedly retained the cave/digging mechanics and failure observation, but stale claims persisted: responses 37ff1b7035084985a7e70dbfae21e5fb and later say no digging actions had executed despite click traces; later responses did recognize unreachable-click errors. Response 03af45152fae4503b3c362598cb5853e inferred Core location and open ground beyond what its unreviewed request screenshot substantiates. Findings are deterministic and should not be conflated with the evaluator score timeline.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 47288e1a6acb43490f7b? cited
- repeating_actions_no_visible_result: unknown screenshot gga-1:cavebots:624 cited
- repeating_actions_no_visible_result: execution b1e6eca4e89e464f8a83adff215d326f falls outside the problem interval
- repeating_actions_no_visible_result: unknown execution 09d924e778c24785b70855276c2505b7 cited
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** 68.5 words across 6 response(s).
- **Useful discoveries:** Tutorial explicitly states hover gives contextual hints, and the visible hint at gga-1:cavebots:24 says RMB moves to a forest area. Screenshots show a pre-existing open corridor with Core-like object at gga-1:cavebots:4, then persistent can't-dig/unreachable feedback from repeated clicks at gga-1:cavebots:68 and later. The initial cave/corridor establishes that gameplay has begun; camera scrolling can shift the view without changing resources or digging. The deterministic metrics show 6 findings averaging exactly 68.5 words and mean strategic latency 8.40302762266947 s.
- **Redundant or stale information:** Repeated recitation of energy regeneration, resource starting values, and the same dig/build objective consumed response space. The initial finding's 'no digging or building actions taken yet' became stale once repeated clicks were in the submitted trace, yet response 37ff1b7035084985a7e70dbfae21e5fb retained it. Later responses repeatedly restated unreachable-block feedback without updating the plan.
- **Incorrect observations:** Response 03af45152fae4503b3c362598cb5853e says Core is approximately (0.48, 0.48) and green open ground lies to the right; its cited request screenshot gga-1:cavebots:188 is not among reviewed_screenshot_ids, so that claim cannot be visually verified here. Response 37ff1b7035084985a7e70dbfae21e5fb states no digging actions had executed despite prior confirmed click executions. The later claim that the Core is at the far-left is inconsistent with the opening reviewed image, where the Core-like unit is visible in the corridor near the right side of the cave.
- **Useful knowledge retained across calls:** The responses did retain basic controls and repeatedly noted that unreachable blocks produce errors, and later findings correctly distinguished passive Energy increases from digging success. Response bda9a6bc3ac74786b3c089bb5ba76bd6 and subsequent responses reflect the no-successful-digging observation; however, subsequent responses did not reliably reconcile that observation with the actual click history or camera shifts.
- **Recommended improvements:** Require each response to reconcile prior findings with submitted executions before carrying them forward: explicitly separate confirmed physical input, visible result, passive score/resource changes, and viewport-only motion. Gate spatial claims on reviewed screenshot IDs and label unreviewed request-image inferences unknown. After explicit unreachable/can't-dig feedback, change the action plan rather than repeating the same target; use hover/contextual hints and confirm any new dig target is adjacent to open ground. Preserve exact deterministic latency and discrepancy metrics, and avoid describing passive score/resource accumulation as action effectiveness.

## off_line — v3228-20261222_170008-gcastarter_r01_04_off_line

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~2.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~6.4s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~5.0s across 4 interval(s).
- **Approximate state time:** active_gameplay ~41.4s, death_or_restart ~6.4s, start_screen ~2.0s.

### Detected problems

- **start_screen 0.2–2.2s (2.0s):** Initial title screen prompts Space to start; Space was executed before gameplay became active.
  - Screenshots: [0.2s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [2.2s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000044.jpg); actions: Space, ArrowDown+ArrowRight ×2.
  - Cause (unknown): not established.
- **death_or_restart 8.8–10.4s (1.6s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [8.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000176.jpg), [10.4s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000208.jpg); actions: ArrowRight+ArrowUp ×3, ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 28.8–30.6s (1.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [28.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000576.jpg), [30.6s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000612.jpg); actions: Space, ArrowLeft ×2.
  - Cause (unknown): not established.
- **death_or_restart 33.8–36.6s (2.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [33.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000676.jpg), [36.6s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000732.jpg); actions: Space, ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 49.8–50.0s (0.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [49.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000996.jpg); actions: none recorded.
  - Cause (unknown): not established.
- **no_input_active_gameplay 3.2–4.6s (1.4s):** Input-free interval falls between active gameplay samples; score stayed at 6. It may be intentional waiting, and the samples do not establish a pause or lifecycle screen.
  - Screenshots: [4.0s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000080.jpg), [2.2s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000044.jpg), [5.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000116.jpg); actions: ArrowRight, Space ×3, ArrowDown+ArrowRight ×4, idle ×3, ArrowLeft+ArrowUp, ArrowDown+ArrowLeft ×5, ArrowDown ×3, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 21.2–22.6s (1.4s):** Input-free interval near the end of the run is bounded by active gameplay screenshots; a new run is already active at the later sample. Intent is unclear.
  - Screenshots: [23.0s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000460.jpg), [19.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000396.jpg), [24.6s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000492.jpg); actions: ArrowLeft+ArrowUp ×3, ArrowRight ×5, ArrowDown+ArrowRight, Space, ArrowDown ×5, ArrowRight+ArrowUp ×5, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **no_input_active_gameplay 39.4–40.4s (1.0s):** Input-free interval occurs during active gameplay; score is 9 at the bounding sample. The evidence does not distinguish intentional waiting from ineffective play.
  - Screenshots: [40.4s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000808.jpg), [36.6s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000732.jpg), [43.2s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000864.jpg); actions: Space ×4, ArrowRight ×7.
  - Cause (unknown): not established.
- **no_input_active_gameplay 46.8–48.0s (1.2s):** Input-free interval is bounded by active gameplay samples. Subsequent rightward input is followed by score increase, but this does not establish what happened during the input-free interval.
  - Screenshots: [45.2s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000904.jpg), [49.8s](../episodes/v3228-20261222_170008-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000996.jpg); actions: ArrowRight ×5, Space ×3.
  - Cause (unknown): not established.

### Visual summary

The run repeatedly entered gameplay and returned to title/restart screens, with maximum visible highscore 41. Directional inputs sometimes plausibly coincided with being on the green line and score gains, so they are not broadly ineffective. No menus or explicit failure messages are established. Deterministic metrics: 7 strategic requests, 1 response, 1 failed, 6 terminal, 1 unanswered; the single-response latency mean/p95/max is 3.5077794269891456 seconds. The finding count is 1 and average finding length is 51 words. Execution metrics report 79 completed and 1 unverified step, zero validation/execution failures, and no requested/executed discrepancies. Confirmed physical inputs match requested signatures where feedback is supplied, except the unverified Space step d8ea80e7c73e4283b5461a98f7610d4f; no physical execution is confirmed for that step. The sole strategic response, 3cd19e0611ec49f29408aef483d681fc, correctly retained score-on-line mechanics and hazards but its assertions about lateral steering and pickup effects exceed what its submitted history established; no visually verified request screenshot gga-1:off_line:484 was available in the reviewed screenshot list.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: cited screenshots do not overlap the problem interval
- death_or_restart: execution 6a85bb4664d64b9895eda9c9ded4d4e5 falls outside the problem interval
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** 51.0 words across 1 response(s).
- **Useful discoveries:** Response 3cd19e0611ec49f29408aef483d681fc captured useful explicit game instructions: score is time spent on the line, Arrow Keys move, blue squares increase health, and orange squares are hazardous. These are directly supported by the OCR-visible title/tutorial text in supplied observations (notably gga-1:off_line:248 and :556).
- **Redundant or stale information:** The response’s “Basic movement controls available” repeats the instructions. “No prior data” was stale by the time of the response: submitted history already contained multiple directional actions and score/lifecycle changes, even though their causal effects were not uniformly established.
- **Incorrect observations:** The claim that left/right steering changes horizontal position and that blue squares are healing items is plausible from the game instructions and appearance, but not established by the submitted execution history. The request screenshot gga-1:off_line:484 was not in reviewed_screenshot_ids, so it cannot be claimed as visually verified. The finding’s “No prior data” also ignores submitted gameplay history. Later active samples show green-line alignment and score progress, but those do not validate those specific mechanics or establish that each Space press did anything.
- **Useful knowledge retained across calls:** There was only one valid response (3cd19e0611ec49f29408aef483d681fc); no subsequent strategic response demonstrates retention. Its retained mechanics are grounded in the displayed tutorial, but the response did not incorporate prior action/result history and no strategic scripts were executed.
- **Recommended improvements:** Require explicit separation of tutorial text, direct visual observation, and hypotheses. Before claiming action effects, compare confirmed physical inputs with adjacent reviewed screenshots and score/objective state; label untested movement direction and pickup effect as hypotheses. Carry forward a concise history of prior runs/actions instead of resetting to “No prior data.” Never claim inspection of a requested screenshot absent from reviewed_screenshot_ids; preserve uncertainty around the unverified Space step. Avoid treating recurring Space presses as effective or ineffective without a defined intended outcome.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 13.80s | N/A | 13.80s | 1 | 1 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 1.42s | 1.00s | 1.38s | 10 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 70 | 0 | 0 | 0 | 0 |
| blarglike | 249 | 0 | 104 | 0 | 0 |
| cavebots | 113 | 0 | 159 | 0 | 0 |
| off_line | 177 | 23 | 0 | 0 | 0 |

## Gameplay outcome assessments and measurement effectiveness

Percentages by outcome use assessed executions; coverage uses eligible execution IDs.

| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/52 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/43 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/63 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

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
| cavebots | 0 | 0 | 0 | 49 | 0 | 0 |
| off_line | 0 | 0 | 0 | 4 | 0 | 0 |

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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0292 | 0.0331 | 0.0331 | 6 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0001 | 0.0002 | 0.0002 | 6 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0297 | 0.0343 | 0.0343 | 6 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0001 | 70 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 5 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.6732 | 1.1177 | 1.1731 | 70 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.3733 | 0.6308 | 0.6308 | 6 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 2.0000 | 2.0000 | 70 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0004 | 0.0013 | 0.0040 | 70 |
| asteroid_capitalist | Strategic request interval (P09) | 10.4829 | 10.6620 | 10.6620 | 5 |
| asteroid_capitalist | Strategic inference duration (P10) | 5.5935 | 5.9460 | 5.9460 | 5 |
| asteroid_capitalist | Total strategic request duration (P11) | 5.6222 | 5.9767 | 5.9767 | 5 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 105.3984 | 123.8319 | 558.5644 | 121 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 104.1280 | 168.0875 | 558.5644 | 70 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 107.2797 | 111.7342 | 113.0044 | 51 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 5 | 5 |
| asteroid_capitalist | Delayed `3700ea225c884bb4b8c9de1c3a5fd993`: 10.662s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0002, P03=0.0308, P04=0.0000, P05=0.0000, P06=0.6720, P07=0.6308, P08=2.0000, P08_processing_duration=0.0003, P09=10.6620, P10=5.7223, P11=5.7531, P12=106.1459, P12_agent_process=105.8713, P12_ppocr_worker_process=106.1459 | 1 |
| asteroid_capitalist | Delayed `4e26c2ba2f8d44cfab2700c0c8969633`: 10.524s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0000, P03=0.0307, P04=0.0000, P05=0.0000, P06=0.5303, P07=0.4927, P08=2.0000, P08_processing_duration=0.0009, P09=10.5243, P10=5.9460, P11=5.9767, P12=106.7603, P12_agent_process=103.8331, P12_ppocr_worker_process=106.7603 | 1 |
| asteroid_capitalist | Delayed `5b8536c94e774cb7883cfd30f46854bf`: 10.483s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0001, P03=0.0278, P04=0.0000, P05=0.0000, P06=0.8172, P07=0.4547, P08=2.0000, P08_processing_duration=0.0003, P09=10.4829, P10=1.3040, P11=1.3318, P12=104.8154, P12_agent_process=123.8319, P12_ppocr_worker_process=104.8154 | 1 |
| asteroid_capitalist | Delayed `88f54410c686403e806b13ffcbcdfb5a`: 10.321s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0001, P03=0.0287, P04=0.0000, P05=0.0000, P06=0.7236, P07=0.2918, P08=1.0000, P08_processing_duration=0.0003, P09=10.3210, P10=5.5935, P11=5.6222, P12=105.9348, P12_agent_process=105.5726, P12_ppocr_worker_process=105.9348 | 1 |
| asteroid_capitalist | Delayed `b0936aa8b31546529f6c27731e540e23`: 10.030s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0001, P03=0.0287, P04=0.0000, P06=0.6604, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.0297, P12=97.1123, P12_agent_process=105.0009, P12_ppocr_worker_process=97.1123 | 1 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0004 | 0.0018 | 249 |
| blarglike | Gameplay callback duration (P06) | 0.0514 | 0.0795 | 0.1015 | 249 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 249 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0025 | 0.0057 | 249 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 107.4975 | 197.9131 | 386.3523 | 482 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 103.7932 | 201.7336 | 386.3523 | 249 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 113.4914 | 128.4684 | 138.8057 | 233 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic screenshot preparation (P01) | 0.2234 | 0.2461 | 0.2461 | 6 |
| cavebots | Strategic prompt construction (P02) | 0.0026 | 0.0038 | 0.0038 | 6 |
| cavebots | Scheduled to inference submission (P03) | 0.2523 | 0.3514 | 0.3514 | 6 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0018 | 0.0034 | 113 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 6 |
| cavebots | Gameplay callback duration (P06) | 0.1383 | 0.5838 | 0.8075 | 113 |
| cavebots | Event loop scheduling delay (P07) | 0.0011 | 0.6309 | 0.6309 | 6 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 6.0000 | 16.0000 | 113 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0020 | 0.0044 | 113 |
| cavebots | Strategic request interval (P09) | 10.3527 | 10.8792 | 10.8792 | 5 |
| cavebots | Strategic inference duration (P10) | 8.2678 | 10.6319 | 10.6319 | 6 |
| cavebots | Total strategic request duration (P11) | 8.5274 | 10.8862 | 10.8862 | 6 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 103.2871 | 192.2278 | 297.7804 | 204 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 101.7874 | 197.8119 | 297.7804 | 113 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 105.9848 | 119.8113 | 123.8368 | 91 |
| cavebots | Delayed strategic requests | N/A | N/A | 5 | 5 |
| cavebots | Delayed `bda9a6bc3ac74786b3c089bb5ba76bd6`: 10.879s vs 10.000s | N/A | N/A | P01=0.2222, P02=0.0021, P03=0.2471, P04=0.0002, P05=0.0000, P06=0.1186, P07=0.0014, P08=1.0000, P08_processing_duration=0.0007, P09=10.8792, P10=7.5562, P11=7.8033, P12=108.0220, P12_agent_process=100.9597, P12_ppocr_worker_process=108.0220 | 1 |
| cavebots | Delayed `013342b1692d45139c06a602eb30e2e7`: 10.403s vs 10.000s | N/A | N/A | P01=0.2435, P02=0.0038, P03=0.2790, P04=0.0003, P05=0.0000, P06=0.5453, P07=0.1234, P08=2.0000, P08_processing_duration=0.0019, P09=10.4030, P10=8.5300, P11=8.8090, P12=118.8613, P12_agent_process=103.3758, P12_ppocr_worker_process=118.8613 | 1 |
| cavebots | Delayed `e5e59a4a39b84699a1ee6dc34e42e687`: 10.353s vs 10.000s | N/A | N/A | P01=0.2461, P02=0.0034, P03=0.3514, P04=0.0003, P05=0.0000, P06=0.5793, P07=0.0007, P08=2.0000, P08_processing_duration=0.0005, P09=10.3527, P10=7.4308, P11=7.7822, P12=113.0336, P12_agent_process=102.4510, P12_ppocr_worker_process=113.0336 | 1 |
| cavebots | Delayed `37ff1b7035084985a7e70dbfae21e5fb`: 10.257s vs 10.000s | N/A | N/A | P01=0.2246, P02=0.0021, P03=0.2543, P04=0.0003, P05=0.0000, P06=0.1258, P07=0.0014, P08=2.0000, P08_processing_duration=0.0007, P09=10.2567, P10=10.6319, P11=10.8862, P12=110.6042, P12_agent_process=102.6498, P12_ppocr_worker_process=110.6042 | 1 |
| cavebots | Delayed `d02784f026ff444ba2eca66757c6d9e9`: 10.241s vs 10.000s | N/A | N/A | P01=0.2126, P02=0.0020, P03=0.2402, P04=0.0002, P05=0.0000, P06=0.1589, P07=0.0004, P08=3.0000, P08_processing_duration=0.0009, P09=10.2413, P10=8.0055, P11=8.2457, P12=104.8386, P12_agent_process=100.3380, P12_ppocr_worker_process=104.8386 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0006 | 0.0006 | 7 |
| off_line | Strategic prompt construction (P02) | 0.0001 | 0.0011 | 0.0011 | 7 |
| off_line | Scheduled to inference submission (P03) | 0.0019 | 0.0028 | 0.0028 | 7 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0004 | 177 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 2 |
| off_line | Gameplay callback duration (P06) | 0.0858 | 0.2341 | 0.3336 | 177 |
| off_line | Event loop scheduling delay (P07) | 3.4933 | 9.7334 | 9.7334 | 6 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 7.0000 | 177 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0011 | 0.0020 | 177 |
| off_line | Strategic request interval (P09) | 9.5268 | 10.0760 | 10.0760 | 6 |
| off_line | Strategic inference duration (P10) | 3.7695 | 4.3909 | 4.3909 | 6 |
| off_line | Total strategic request duration (P11) | 3.7721 | 4.3924 | 4.3924 | 6 |
| off_line | Agent/OCR worker CPU utilization (P12) | 101.6327 | 143.8109 | 225.6046 | 334 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.3669 | 121.1406 | 225.6046 | 177 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 107.6186 | 147.3769 | 173.9682 | 157 |
| off_line | Delayed strategic requests | N/A | N/A | 1 | 1 |
| off_line | Delayed `67262534fb404de19a06b9d3fb3bf8a7`: 10.076s vs 10.000s | N/A | N/A | P01=0.0005, P02=0.0001, P03=0.0015, P04=0.0000, P06=0.1303, P07=9.7334, P08=2.0000, P08_processing_duration=0.0001, P09=10.0760, P10=4.3909, P11=4.3924, P12=102.4983, P12_agent_process=106.6626, P12_ppocr_worker_process=102.4983 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 117 | 0 | 117 | 0 |
| off_line | 0 | 0 | 0 | 0 |
