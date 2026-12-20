# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist

Duration: 101.31s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 4.864904673936932/7.714947424014099/7.714947424014099 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=1; execution failures=0; confirmed requested/executed discrepancies=100.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~34.5s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~17.2s across 1 interval(s).
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~61.8s, death_or_restart ~34.5s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 8 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 4.864904673936932; p95 7.714947424014099; max 7.714947424014099 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 1; execution 0; input discrepancies 100.

### Detected problems

- **start_screen 0.2–5.0s (4.8s):** Title/PLAY screen was present at episode start; an initial left-click action was issued, but this sample still shows the title screen. The next sampled screenshot is active gameplay. The supplied trace includes a rejected script (aim-up-fire-hold), but that is not evidence that it caused the delay.
  - Screenshots: [0.2s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.0s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000100.jpg); actions: left mouse ×2, idle, a + left mouse, s + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 66.8–101.3s (34.5s):** Completed-game title screen is visible by 82.4s and persists. Actions during this period were still issued, but did not restart the game; subsequent samples continue to show the earned-$430 screen.
  - Screenshots: [66.8s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001336.jpg), [70.6s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001412.jpg), [75.0s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001500.jpg); actions: ArrowRight+w ×2, w, left mouse ×2.
  - Cause (confirmed): Gameplay ended after lives were exhausted; the screen explicitly displays completion and $430 earned..
- **repeating_actions_no_visible_result 82.4–99.6s (17.2s):** Repeated click/aim-fire actions continued on the completed-game screen without visible lifecycle change or restart. Samples at 82.4, 92.6, and 99.6 all remain on the same earnings screen. Repetitions include the long candidate groups; no new score or gameplay state appears.
  - Screenshots: [82.4s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001648.jpg), [92.6s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001852.jpg), [99.6s](../episodes/v2046-20261220_140355-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001992.jpg); actions: left mouse ×9.
  - Cause (likely): not established.

### Visual summary

Gameplay ran from the initial title screen into active play, reaching $430 before ending. Most sampled periods show progress, so broad repeated-action candidates cannot be labeled ineffective: score rose during them, including $100 to $160 and $250 to $430. The clearest ineffective period is repeated inputs after the completed-game screen appeared. There are no clearly established input-free active-gameplay intervals from the supplied reviewed screenshots. Deterministic metrics: 15 strategic requests/responses, 0 failures/timeouts/invalids; mean latency 4.864904673936932s, p95/max 7.714947424014099s; one validation failure (aim-up-fire-hold), zero execution failures. Requested-vs-observed discrepancies are numerous, including missing requested keys/buttons despite confirmed physical input; this establishes input-signature mismatches, not the gameplay cause of stagnation.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 34.1 words across 15 response(s).
- **Useful discoveries:** The title screen explicitly states WASD/arrow movement and mouse aim/shoot. In gameplay, the score rose from 0 to 430, and the life icons visibly fell to one before the game-completion screen. These concrete facts support identifying active gameplay and eventual completion. Repeated fire/aim actions sometimes coincided with score gains, so they must not be called no-result across those spans.
- **Redundant or stale information:** Some exact request screenshots in the findings (e.g. IDs beyond the reviewed list) were not supplied as reviewed screenshots and cannot be independently verified here. Repeated directional-script recommendations after the completed screen became visible were stale. Deterministic latency and discrepancy data should be quoted directly rather than inferred from narrative findings.
- **Incorrect observations:** Response 91bfdcca096f4f9a8aa6b0130b770336 says the ship was bottom-left and recommends mouse aiming, consistent with visible title controls and early gameplay, but reports of kills are only directly confirmed by score changes, not by the cause of each kill. Response 8c634760736f4eea85972d1d44a6b73d overstates a top-left ship/formation interpretation. Response 65d23df86d9b47c8881ea0ee9d554465 says the player moved left, but the screenshots show changing player position and the player ship is not always confidently identifiable from single samples. Response b9c1db5ad11c42f5a858d8503edb619d incorrectly calls the post-game screen a menu where lives ran out; the reviewed screenshots show a congratulations/$430 completion screen. Claims about specific enemy formations, aim effectiveness, and precise orientation remain unverified where based on unreviewed request IDs or pixel-change estimates.
- **Useful knowledge retained across calls:** The later responses consistently retained the $430 final score and increasingly recommended restarting, but continued to recommend aim/fire scripts after the completed screen was visible. Thus restart knowledge was present but not acted on; it did not fully override stale combat recommendations. The findings count is exactly 15, with average findings length 34.13333333333333 words.
- **Recommended improvements:** Require each strategic finding to distinguish direct visual evidence from inference, and only describe screenshots included in reviewed_screenshot_ids as visually verified. Add an explicit terminal-state lock: once a completion/title screen with earnings is observed, stop recommending combat scripts and prioritize a restart action only if restart is requested and physically supported. Compare requested signatures with confirmed held inputs before claiming that a control was executed as requested; missing keys/buttons mean only partial feedback, not faithful execution. Treat scoreboard plateaus as bounded observations and avoid calling repeated actions ineffective when score, position, objective, or lifecycle visibly changes.

### LLM-generated scripts

Proposed: 21; registered: 20; rejected: 1.
- `aim-right-fire-hold`: left at (0.70, 0.40) for 200ms; selected by the CPU 14 time(s).
- `aim-up-fire-hold`: left at (0.50, 0.20) for 200ms; selected by the CPU 3 time(s).
- `move-right-fire`: d+left at (0.60, 0.40) for 200ms; selected by the CPU 9 time(s).
- `aim-up-right-fire`: left at (0.70, 0.25) for 200ms; selected by the CPU 3 time(s).
- `aim-up-left-fire`: left at (0.30, 0.25) for 200ms; selected by the CPU 3 time(s).
- `aim-down-right-fire`: left at (0.70, 0.65) for 200ms; selected by the CPU 3 time(s).
- `aim-down-left-fire`: left at (0.30, 0.65) for 200ms; selected by the CPU 3 time(s).
- `aim-center-fire`: left at (0.50, 0.40) for 200ms; selected by the CPU 3 time(s).
- `aim-up-fire-move-right`: left at (0.50, 0.25) for 100ms; d for 100ms; selected by the CPU 3 time(s).
- `aim-right-fire-move-up`: left at (0.70, 0.40) for 100ms; w for 100ms; selected by the CPU 4 time(s).
- `aim-up-right-fire-hold`: left at (0.70, 0.25) for 200ms; selected by the CPU 40 time(s).
- `aim-down-right-fire-hold`: left at (0.70, 0.65) for 200ms; selected by the CPU 39 time(s).
- `aim-center-fire-hold`: left at (0.50, 0.40) for 200ms; selected by the CPU 33 time(s).
- `aim-up-left-fire-hold`: left at (0.30, 0.25) for 200ms; selected by the CPU 3 time(s).
- `aim-down-left-fire-hold`: left at (0.30, 0.65) for 200ms; selected by the CPU 3 time(s).
- `aim-down-fire-hold`: left at (0.50, 0.65) for 200ms; selected by the CPU 3 time(s).
- `aim-left-fire-hold`: left at (0.30, 0.40) for 200ms; selected by the CPU 6 time(s).
- `aim-far-right-fire-hold`: left at (0.90, 0.50) for 200ms; selected by the CPU 18 time(s).
- `aim-far-right-up-fire-hold`: left at (0.90, 0.25) for 200ms; selected by the CPU 3 time(s).
- `aim-far-right-down-fire-hold`: left at (0.90, 0.75) for 200ms; selected by the CPU 3 time(s).

### Requested versus executed inputs

- At 1.6136613530106843s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.614335263031535s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.417906570015475s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.02478257502662s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.8179152340162545s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.616616398037877s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.416908869985491s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.408862451033201s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.63197001098888s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.418546912027523s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.250531358004082s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.45496690098662s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.279128089023288s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 16.245452511997428s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 16.846879860037006s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 17.878004016994964s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 18.490745779010467s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.113252394017763s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 19.90419370098971s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 21.56559032498626s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 22.38070363603765s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 23.594771637988742s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 24.977852146024816s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 25.57929815998068s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 26.216804739029612s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 26.824960772006307s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.42141614702996s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.0352088320069s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.657342719030567s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 30.891856283007655s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.705637875013053s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 32.67670267203357s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 33.278124171018135s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 34.32432788400911s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 34.94816347700544s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.56521115498617s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.17315032199258s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.788859997992404s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.412981587985996s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.023504696029704s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.99572441302007s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 39.59565328003373s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.22896517603658s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.8428194290027s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 41.44943790702382s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.07832311099628s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.69226482900558s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 43.87750770500861s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.476851354003884s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 45.10724902898073s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 45.7286289720214s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.342607970000245s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.95904856000561s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 48.54459656501422s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 49.16069267800776s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 49.78118681901833s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 51.006359616992995s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 51.8187272970099s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 52.99400335300015s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.593061316991225s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 54.22134576499229s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 54.83965132699814s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 55.639591986022424s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 56.88532894500531s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 57.465895662026014s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 58.06485518201953s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.05810777202714s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.656077724008355s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.48939210502431s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 62.1389561460237s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 62.936756879033055s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 63.51634280500002s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 64.11898525001016s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 65.10975242499262s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 65.71175910701277s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 66.54290147003485s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 67.34097824199125s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 68.14243757398799s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 69.17682978801895s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.75285186298424s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 70.35298196203075s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 71.34653147199424s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 71.9438765530358s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.77316101902397s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.61460065701976s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 75.40708131500287s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 75.9849097020342s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 76.97883982799249s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.57583985099336s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 81.78414792002877s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 82.3876597500057s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.37655067601008s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 87.58066029701149s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 88.18531872000312s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.97707021399401s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 93.5872541370336s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 94.18762992002303s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 95.17967994901119s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 99.5857107960037s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 100.184978528996s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2046-20261220_140355-gcastarter_r01_02_off_line

Duration: 100.22s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.5239856171964976/2.916876406990923/2.916876406990923 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=84.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~29.0s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.2s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~66.6s, death_or_restart ~29.0s, start_screen ~4.4s.
- **Trace candidates for visual confirmation:** 14 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 2.5239856171964976; p95 2.916876406990923; max 2.916876406990923 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 84.

### Detected problems

- **start_screen 0.2–4.6s (4.4s):** Initial title screen displayed before gameplay began; Space was requested and confirmed as physical input.
  - Screenshots: [0.2s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.6s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000092.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): The screenshot explicitly says press space to start; Space input was confirmed..
- **death_or_restart 13.8–26.2s (12.4s):** Gameplay ended and the title/restart screen showed score 20, followed by a new run. Space requests near this transition do not establish a confirmed cause.
  - Screenshots: [13.8s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000276.jpg), [18.0s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000360.jpg), [22.2s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000444.jpg); actions: idle ×2, ArrowUp, ArrowRight, ArrowLeft+Space.
  - Cause (likely): not established.
- **death_or_restart 39.6–52.2s (12.6s):** A new title/restart state appears around the score-30 game end. Repeated Space actions are not established as ineffective across the period because gameplay transitions are evidenced subsequently.
  - Screenshots: [39.6s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000792.jpg), [43.4s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000868.jpg), [48.0s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000960.jpg); actions: Space, idle, ArrowLeft+Space, ArrowRight+ArrowUp, ArrowRight+Space.
  - Cause (unknown): not established.
- **death_or_restart 82.0–86.0s (4.0s):** A title/restart state at score 0 is followed by active gameplay, indicating another lifecycle transition.
  - Screenshots: [82.0s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001640.jpg), [86.0s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001720.jpg); actions: idle ×2, ArrowLeft, ArrowRight, Space.
  - Cause (likely): not established.
- **no_input_active_gameplay 79.4–80.6s (1.2s):** Active gameplay is visible at the bounding samples. The blank-key intervals may be intentional waiting: game score rises from 0 at 79.2 to 0 at 80.2, then 0 at 81.2 while the player appears off the line. Screenshots support an exposed idle interval but not whether intentional.
  - Screenshots: [82.0s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001640.jpg), [77.6s](../episodes/v2046-20261220_140355-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001552.jpg); actions: ArrowUp ×2, Space ×5, idle ×6, ArrowDown+ArrowRight, ArrowDown+Space ×2, ArrowUp+Space ×2, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowDown ×3, ArrowLeft ×2, ArrowRight ×2.
  - Cause (unknown): not established.

### Visual summary

Repeated short runs were interspersed with restart/title screens and active play. Gameplay scores fluctuated substantially (including drops to 0), and many samples show the player off the green line. No sampled active interval proves a sustained input-free stall; blank-key actions and no-input windows are plausibly deliberate waiting. The large repeated idle and Space candidate groups are not supported as repeated no-result behavior because later sampled score, lifecycle, or player state changes. Deterministic metrics: 15 strategic requests and responses, zero failures, mean latency 2.5239856171964976 s, p95/max 2.916876406990923 s; 209 confirmed physical input observations. Requested-vs-confirmed discrepancies all report actual input confirmed, but listed requested keys were missing in observed-held-key feedback; this is execution discrepancy evidence, not proof the unobserved keys caused an in-game result. Average findings length is 43.333333333333336 words across 15 findings.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 43.3 words across 15 response(s).
- **Useful discoveries:** The useful rule discovery is grounded directly in the title screen: arrow keys move; score is time on the line; green line preserves health, blue squares increase health, orange squares drain it quickly (gga-1:off_line:4). Responses repeatedly recommend centering on the line and use that observation to interpret low scores and runs (response_ids b5345464a56e47b7a698c1f408dc78a9, d70ed8e7629e424eb77a1fcdfe564a9e).
- **Redundant or stale information:** The repeated 'restart and use idle or up-arrow' recommendation became stale as the visible player often appeared displaced and runs repeatedly ended. Responses continued echoing essentially the same guidance from b5345464a56e47b7a698c1f408dc78a9 through bdde73cf17714618a7693e866305e49c. Also, later responses used screenshot IDs from request windows, but many were not in reviewed_screenshot_ids; their visual claims cannot be independently verified here.
- **Incorrect observations:** The finding that the player 'must stay centered' and that idle or up-arrow should maintain position is not established by the sampled screenshots or by the action history; screenshots show both on-line and off-line player positions, while many strategic execution records say physical_execution_confirmed=false. Findings also repeatedly characterize run scores as 17/20/etc. but are based on mixed screenshot windows and should not be treated as guaranteed current state. The submitted execution history confirms requested key mismatch for listed execution IDs, while actual physical input was still confirmed; it does not establish that all requested keys were delivered.
- **Useful knowledge retained across calls:** Subsequent findings consistently retained the basic game mechanics (line score, arrow steering, hazard colors) from the earliest response, and scores/high-score estimates were refreshed across the chronological responses. However, the strategic recommendation did not adapt to repeated low runs or the visible off-line player, indicating partial retention without successful updating.
- **Recommended improvements:** Separate direct visual evidence from inferred mechanics; preserve the title-screen instructions as the source of rules, but avoid asserting a precise successful control strategy without testing. On each response, restrict claims to reviewed screenshots and label unreviewed request screenshots as unavailable. Compare requested key signatures with confirmed observed-held keys, and flag missing keys explicitly without equating actual_input_confirmed=true with full signature delivery. Re-evaluate prior recommendations when repeated runs produce low scores instead of carrying forward idle/up-arrow as settled advice. Deterministic findings count and mean word length should be reported exactly as supplied (15 and 43.333333333333336).

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2124110219883732s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0110855939565226s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.81264590396313s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412464594992343s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.2122799279750325s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011624367965851s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.814453450962901s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.411311304953415s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.21354326599976s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.018562691984698s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.81404313800158s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.616672775999177s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.214529483986553s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.013130443985574s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.816015683987644s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.61106824298622s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.013666396960616s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.81428618298378s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 22.01711008598795s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.620153625961393s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.21441140800016s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.81112170300912s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.610887615999673s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.610290644981433s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.41732346295612s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.416091349965427s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 31.01193226396572s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.41159115097253s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.21396488300525s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.21300525299739s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 36.01482985296752s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 37.410713994002435s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.21132517699152s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 39.010846763965674s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 41.01434173900634s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 41.813405547s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 42.41008973499993s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.81129298900487s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 46.61485221696785s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 47.4165166390012s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.01032480498543s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.810333306959365s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.609499548969325s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.4148609819822s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 52.61653291300172s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.215940915979445s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.41045104799559s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.21016035997309s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.01116509200074s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 59.812115323962644s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 61.21073761198204s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.8116806189646s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 62.01443762698909s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.60957414098084s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 64.21022055100184s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 64.81369651400018s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 65.61370470799739s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 66.4096782769775s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 69.00868739496218s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.80925369699253s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 70.61104536999483s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.41399459599052s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 72.21445663296618s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 73.60999445099151s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 74.41310474998318s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.4126922399737s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 77.01314762199763s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 77.81485886499286s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 80.61003662698204s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 83.41174978000345s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 84.01126592996297s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 84.81285255000694s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.00814518099651s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 87.81002470199019s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.8122764689615s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.60954117396614s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 91.2115470689605s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 93.40841332700802s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 94.20910306397127s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.01118445396423s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.81232504697982s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.61074324900983s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.81285753200063s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 99.2086779109668s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2046-20261220_140355-gcastarter_r02_01_asteroid_capitalist

Duration: 101.35s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 14 responses; latency mean/p95/max = 5.525035566708539/7.964093543996569/7.964093543996569 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=3; execution failures=0; confirmed requested/executed discrepancies=111.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~10.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~84.8s, death_or_restart ~10.6s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 2 input-free; 9 repeated-action windows.
- **Strategic LLM latency:** mean 5.525035566708539; p95 7.964093543996569; max 7.964093543996569 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 3; execution 0; input discrepancies 111.

### Detected problems

- **start_screen 0.2–6.0s (5.8s):** Initial title screen with Play and control instructions. A click was executed but the sampled screen still shows the title; gameplay is active by the next sample.
  - Screenshots: [0.2s](../episodes/v2046-20261220_140355-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.0s](../episodes/v2046-20261220_140355-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000120.jpg); actions: left mouse ×2, idle, a + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 90.8–101.4s (10.6s):** Gameplay ended and the title-style completion screen displays congratulations and $630. It persisted across later samples; this is completion, not evidence of player death. Subsequent lack of input is consistent with waiting on the terminal screen.
  - Screenshots: [90.8s](../episodes/v2046-20261220_140355-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001816.jpg), [94.6s](../episodes/v2046-20261220_140355-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001892.jpg), [98.4s](../episodes/v2046-20261220_140355-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001968.jpg); actions: left mouse ×4, d.
  - Cause (confirmed): not established.

### Visual summary

The run begins on the title screen, transitions to active combat by 6.0s, reaches $630, and ends on a congratulations/completion screen from 90.8s through the end. Score changes demonstrate progress during several repeated click patterns, so they should not be described as having no visible result. A clear sampled score plateau occurs at $430 from 55.2s to 70.4s amid confirmed input, but the samples do not establish a specific causal failure. The deterministic trace reports 15 strategic requests, 14 responses, 1 unanswered, mean latency 5.525035566708539s, p95 7.964093543996569s, max 7.964093543996569s; 3 script validation failures. Model-reported findings: 14, averaging 35.357142857142854 words. Several actual strategic actions used by the gameplay trace are unavailable in the sparse screenshot action excerpts; only listed execution IDs are cited above.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 35.4 words across 14 response(s).
- **Useful discoveries:** Asteroid Capitalist title screen explicitly states WASD or arrows move and mouse aims/shoots. Strategic responses appropriately noted early score gains and later movement/aiming results; response 9684f6378caf48f19ba51ef226abe4c4 cited score rising from $0 to $20, and dbc4923fe8104b89ac0feb5b224ad9b3 updated the position observation while score advanced to $260. These are supported by reviewed frames such as gga-1:asteroid_capitalist:120, :224, and :960.
- **Redundant or stale information:** The recurring reminder that firing/aiming scripts were effective and movement sometimes changed ship position became repetitive. The 39-repeat left-click pattern was summarized again without recognizing that score eventually rose; conclusions need to be refreshed against the latest available reviewed samples. Responses 650e1d3c9301422ba0d9f89a513892fe and 883d73c05ef4474292a960b7970f8584 both report the $430 plateau, then later evidence changes the picture.
- **Incorrect observations:** Response 6a2761a175774bd8ad50694cb321d4ae called the $630 title screen a death and recommended restart. Reviewed screenshot gga-1:asteroid_capitalist:1816 explicitly says “Congratulations, you earned $630,” establishing completion, not death. Response 82d39b84df2447e8b8eceeeffdadaf63 claims far-right aim scripts effective, but available reviewed samples show only later total score $630 and do not establish those scripts caused the increase. Earlier claims that specific shots caused gains should be qualified where several actions and long gaps separate screenshots.
- **Useful knowledge retained across calls:** The control guidance persisted across responses, and later reports continued recognizing score milestones: response 3867075b3ad749649e3bc5acd936222e notes score $510 and response 82d39b84df2447e8b8eceeeffdadaf63 notes $590. However, the mistaken death interpretation in response 6a2761a175774bd8ad50694cb321d4ae was not corrected in the supplied subsequent findings.
- **Recommended improvements:** Require each finding to identify whether its requested screenshot IDs are in the reviewed set; do not assert visual verification of unreviewed frames. Separate observable facts (score, ship count, visible position) from inferred causality, and compare the newest sample with prior memory before retaining a plateau or script-success claim. Add an explicit terminal-state check for victory/congratulations text versus death/restart evidence. Avoid batch-level no-result labels if any sampled score, objective, player-position, or lifecycle change occurs; deterministic metrics must be quoted exactly.

### LLM-generated scripts

Proposed: 35; registered: 32; rejected: 3.
- `aim-right-fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 15 time(s).
- `aim-up-fire`: left at (0.50, 0.10) for 200ms; selected by the CPU 9 time(s).
- `w-aim-right-fire`: w+left at (0.90, 0.50) for 200ms; selected by the CPU 3 time(s).
- `w-aim-up-fire`: w+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `d-aim-right-fire`: d+left at (0.90, 0.50) for 200ms; selected by the CPU 3 time(s).
- `d-aim-up-fire`: d+left at (0.50, 0.10) for 200ms; selected by the CPU 6 time(s).
- `a-aim-left-fire`: a+left at (0.10, 0.50) for 200ms; selected by the CPU 3 time(s).
- `s-aim-down-fire`: s+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `aim-right-up-fire`: left at (0.90, 0.10) for 200ms; selected by the CPU 12 time(s).
- `aim-right-down-fire`: left at (0.90, 0.90) for 200ms; selected by the CPU 12 time(s).
- `aim-left-up-fire`: left at (0.10, 0.10) for 200ms; selected by the CPU 6 time(s).
- `aim-left-down-fire`: left at (0.10, 0.90) for 200ms; selected by the CPU 6 time(s).
- `aim-center-up-fire`: left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `aim-center-down-fire`: left at (0.50, 0.90) for 200ms; selected by the CPU 0 time(s).
- `aim-center-left-fire`: left at (0.10, 0.50) for 200ms; selected by the CPU 0 time(s).
- `aim-center-right-fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 0 time(s).
- `aim-up-left-fire`: left at (0.10, 0.10) for 200ms; selected by the CPU 0 time(s).
- `aim-up-right-fire`: left at (0.90, 0.10) for 200ms; selected by the CPU 0 time(s).
- `move-right-aim-right-fire`: d for 150ms; left at (0.90, 0.50) for 200ms; selected by the CPU 10 time(s).
- `move-right-aim-right-up-fire`: d for 150ms; left at (0.90, 0.10) for 200ms; selected by the CPU 15 time(s).
- `move-right-aim-right-down-fire`: d for 150ms; left at (0.90, 0.90) for 200ms; selected by the CPU 10 time(s).
- `aim-right-center-fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 3 time(s).
- `move-right-aim-right-center-fire`: d for 150ms; left at (0.90, 0.50) for 200ms; selected by the CPU 5 time(s).
- `aim-far-right-center-fire`: left at (0.95, 0.50) for 200ms; selected by the CPU 6 time(s).
- `aim-far-right-up-fire`: left at (0.95, 0.10) for 200ms; selected by the CPU 3 time(s).
- `aim-far-right-down-fire`: left at (0.95, 0.90) for 200ms; selected by the CPU 6 time(s).
- `move-right-aim-far-right-fire`: d for 150ms; left at (0.95, 0.50) for 200ms; selected by the CPU 5 time(s).
- `move-right-aim-far-right-up-fire`: d for 150ms; left at (0.95, 0.10) for 200ms; selected by the CPU 10 time(s).
- `move-right-aim-far-right-down-fire`: d for 150ms; left at (0.95, 0.90) for 200ms; selected by the CPU 10 time(s).
- `move-left-aim-center-fire`: a for 150ms; left at (0.30, 0.50) for 200ms; selected by the CPU 5 time(s).
- `move-left-aim-center-up-fire`: a for 150ms; left at (0.30, 0.20) for 200ms; selected by the CPU 0 time(s).
- `move-left-aim-center-down-fire`: a for 150ms; left at (0.30, 0.80) for 200ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.613596438022796s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.815891587990336s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.618294324027374s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.217589161009528s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.0194766410277225s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.81997242703801s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.618036478001159s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.613665829994716s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.827313529036473s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.632636809023097s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.451378855039366s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.662719823012594s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.245529528998304s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 16.22996287199203s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 17.027930813026614s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.852168557001278s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 19.07837807299802s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 20.306286617997102s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.510985416010953s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 22.493795221031178s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 23.094863339036237s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 23.90593455301132s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.500527775031514s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 25.33532723103417s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 26.576323260029312s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 27.554248214000836s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 28.545205708011054s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 29.145131973025855s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 30.36763484001858s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.180417739029508s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 31.99007853603689s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 33.18840744602494s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 33.78891914000269s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 35.58253852103371s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 36.82244930398883s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 38.08333895698888s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 39.28866492502857s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 39.88915642199572s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 40.87976689601783s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 41.478303062031046s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.109504720021505s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.915099192992784s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 43.71838979003951s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.
- At 44.73898909101263s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 45.979638422024436s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 46.769272478995845s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 47.94578382698819s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 48.5448403400369s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 49.14465791202383s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 49.77386630803812s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 50.38941480702488s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 51.0172029560199s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 51.61786480399314s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 52.23983673303155s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 52.85760346602183s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 53.47397801600164s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 54.29502709698863s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 55.52695487398887s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 56.696076719032135s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 57.29529774200637s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 57.93166176404338s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 58.5415962220286s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.160683866008185s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.78378289198736s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.398338547034655s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.37617962801596s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.97521185601363s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 62.61166494601639s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 63.22322250204161s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 64.03791395702865s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 64.85027421603445s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 66.02932495402638s: missing keys ['ArrowUp', 'd'], missing buttons [], wheel mismatch=False.
- At 66.62633639900014s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.26486867200583s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.87296678300481s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 68.4949378320016s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.11999607703183s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 69.72275427199202s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 70.52671533101238s: missing keys ['ArrowUp', 's'], missing buttons [], wheel mismatch=False.
- At 71.34651311504422s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 72.512085216993s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.11150733800605s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.74439316103235s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 74.76373173802858s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 75.7670091399923s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 76.785499034042s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.59247513499577s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 78.7600007050205s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 79.35986570903333s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 80.37825453403639s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 81.00956325500738s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 81.62746686802711s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 82.62320754001848s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.44281561800744s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 84.25513559300452s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 85.07399416499538s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 86.24100653303321s: missing keys ['ArrowLeft', 'w'], missing buttons [], wheel mismatch=False.
- At 87.24345579103101s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 88.2596099509974s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.2949441029923s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.91714541602414s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 90.53348831902258s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 91.19608882401371s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 92.2149950620369s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 93.2278175970423s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 94.59499505202984s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 95.19501352502266s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 96.2301285060239s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 97.24868002900621s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 98.27699012402445s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 99.24698185099987s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2046-20261220_140355-gcastarter_r02_02_off_line

Duration: 100.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.5067425438552164/2.79757775797043/2.79757775797043 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=91.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~31.0s across 5 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~64.7s, death_or_restart ~31.0s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 7 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 2.5067425438552164; p95 2.79757775797043; max 2.79757775797043 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 91.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Episode begins on the title/start screen, which says press space to start. Space was physically confirmed in execution 7d578399ee98445cac3da5968d9d6f4c; active play is visible by the next reviewed sample.
  - Screenshots: [0.2s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): Initial title screen awaiting start input..
- **death_or_restart 34.2–38.6s (4.4s):** Title/restart state is visible at 34.2, following gameplay at 30.0; the later finding reports repeated death/restart cycles and restart-space attempts. Bounds approximate the transition between reviewed samples.
  - Screenshots: [34.2s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000684.jpg), [38.6s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000772.jpg); actions: idle, Space ×2, ArrowRight+Space, ArrowRight.
  - Cause (likely): not established.
- **death_or_restart 51.4–55.6s (4.2s):** Gameplay at 47.6 transitions to title/restart at 51.4. A repeated Space-only candidate spans 40.0–60.2, but this interval includes score changes and multiple life cycles, so it is not classified as no-result repetition.
  - Screenshots: [51.4s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001028.jpg), [55.6s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001112.jpg); actions: idle, ArrowLeft ×2, ArrowUp, ArrowDown+ArrowLeft.
  - Cause (likely): not established.
- **death_or_restart 59.8–64.0s (4.2s):** Gameplay at 55.6 is followed by a title/restart screen at 59.8; score is 8. Restart-space is among the submitted actions during the broader interval.
  - Screenshots: [59.8s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001196.jpg), [64.0s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001280.jpg); actions: ArrowUp, Space, idle, ArrowLeft+ArrowUp, ArrowDown+ArrowRight.
  - Cause (likely): not established.
- **death_or_restart 68.0–82.0s (14.0s):** Gameplay at 64.0 (score 21) is followed by title/restart at 68.0 (score/highscore 25); the likely transition includes a life ending and score reset, not menu-only idle.
  - Screenshots: [68.0s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001360.jpg), [73.6s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001472.jpg), [78.2s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001564.jpg); actions: idle ×2, ArrowUp, ArrowUp+Space, ArrowRight+ArrowUp.
  - Cause (likely): not established.
- **death_or_restart 95.6–99.8s (4.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [95.6s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001912.jpg), [99.8s](../episodes/v2046-20261220_140355-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001996.jpg); actions: idle, ArrowLeft ×2, ArrowRight ×2.
  - Cause (unknown): not established.

### Visual summary

The run repeatedly alternates between active play and title/restart screens. Scores and player position change across most active samples, so the long Space-only repeated-action candidate cannot be called ineffective. The trace reports 15/15 strategic responses, zero failures/timeouts/invalid responses, mean latency 2.5067425438552164 s, p95 2.79757775797043 s, max 2.79757775797043 s. Many requested-vs-observed key discrepancies are recorded, but actual input was confirmed for each listed discrepancy; they establish missing requested keys, not absence of all physical input. No reviewed screenshot pair establishes a sustained input-free active-play interval or menu. No findings directly establish the causal reason for deaths beyond visible score/lifecycle resets and the title instructions.

### Strategic LLM Memory

- **Average findings length:** 37.0 words across 15 response(s).
- **Useful discoveries:** The title screen directly explains the objective: score is time on the line, stay on the green line, blue squares increase health, and orange squares drain health quickly (gga-1:off_line:4). In the first response, the strategic finding says the score is time on the green line and identifies restart resets (response_id 1dba12b4d9a34d2799c1fd83101e308d). Later screenshots show repeated score resets and on/off-line player placements, consistent with using this mechanic as working context.
- **Redundant or stale information:** The same basic line/health/restart explanation was repeated through many responses. The claimed current highscore of 22 in responses 62c80d5441af46d78f2a9437a61e79bb and 38ec6782543d481996869f7e8783e038 was stale by screenshot gga-1:off_line:1360, which shows 25; subsequent responses did update it to 25.
- **Incorrect observations:** The repeated claim that ArrowUp alone keeps the player on the line is overgeneralized: screenshots show the player well off-line at gga-1:off_line:856, gga-1:off_line:952, gga-1:off_line:1112, and gga-1:off_line:1816. Also, response 62c80d5441af46d78f2a9437a61e79bb states a highscore of 22 despite later evidence eventually raising it to 25. Findings refer to score reset/restart mechanics, but the reviewed screenshot set does not confirm exact death causes or every intervening restart.
- **Useful knowledge retained across calls:** Useful objective/health knowledge was retained from response 1dba12b4d9a34d2799c1fd83101e308d into later findings, and the response at 62c80d5441af46d78f2a9437a61e79bb refined the movement account to ArrowUp and later reports updated highscore to 25. However, responses 38ec6782543d481996869f7e8783e038 and 91d9b3e51f4d4cd8888e5930a2c2ece8 continued asserting ArrowUp reliably kept the player on the line despite visible off-line states in their reviewed histories.
- **Recommended improvements:** With 15 findings averaging 37.0 words each, keep persistent memory compact and distinguish observed facts from hypotheses. Each response should state screenshot ID and current score/player position/lifecycle, update highscore from the latest reviewed image, and avoid carrying forward unverified causal claims. Compare requested key signatures with confirmed physical input separately: a missing key does not mean no input occurred. When reviewed screenshots span restart/title states, do not infer continuous active gameplay or ineffective repetition from elapsed time alone; bracket conclusions by adjacent samples and explicitly note unreviewed intervals.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2116514469962567s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0108412710251287s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8118039359687828s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412286567967385s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.211162563995458s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.010550721024629s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.8145667890203185s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.412071827973705s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.213758672005497s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.016051643993706s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.813936410006136s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.615265242988244s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.214495768013876s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.011631105968263s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.815974037977867s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.610664916981477s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 20.21019354398595s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.811968776979484s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.013575961987954s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.613417331012897s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 23.41507740598172s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.014665023016278s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.809800237009767s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.611305681988597s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.410729960014578s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.209939896012656s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.81052106601419s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.611012878012843s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 32.411816424981225s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.2113598069991s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 33.41328235401306s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.01355121697998s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 35.81303632899653s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.609631014987826s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.20949170499807s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.00928256101906s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 38.81021674501244s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.61963161500171s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.41065817599883s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 43.009801990992855s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 45.81104032299481s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.61234069499187s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.41395677899709s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 47.61433727102121s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 49.20996772701619s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 49.80896594800288s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.60902137297671s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 50.814910658984445s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.41373884899076s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 53.211925434996374s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.013442634022795s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.81051479798043s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.6105904810247s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 55.81433716398897s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 57.40944453899283s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 58.21014798997203s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 59.0134613320115s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 61.809196372982115s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.609776002995204s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.40992397197988s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.21116791898385s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 65.01311483699828s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 65.81182320299558s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 66.60977147199446s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.00962911196984s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 70.81261054199422s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 74.80821668199496s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 75.60902482102392s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.41134711401537s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 77.21136979898438s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 78.01482362597017s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.00733770098304s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.8082095910213s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 81.40947513200808s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 82.20981026400113s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 82.41594096302288s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.01152213301975s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.80716129799839s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.60930879297666s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.40865979797672s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 87.20755268196808s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.2111304239952s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 91.00845377199585s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.80729181400966s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.60734226199565s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.40851111902157s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 94.20871791098034s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.60888434498338s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 97.2076265590149s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.00746933696792s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 98.8075092160143s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2046-20261220_140355-gcastarter_r03_01_asteroid_capitalist

Duration: 100.85s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 4.616437924470907/6.434205565019511/6.434205565019511 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=70.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.3s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~82.0s, death_or_restart ~13.3s, start_screen ~5.4s.
- **Trace candidates for visual confirmation:** 6 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 4.616437924470907; p95 6.434205565019511; max 6.434205565019511 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 70.

### Detected problems

- **start_screen 0.2–5.6s (5.4s):** Initial title/instructions screen with Play button before active gameplay.
  - Screenshots: [0.2s](../episodes/v2046-20261220_140355-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.6s](../episodes/v2046-20261220_140355-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000112.jpg); actions: left mouse ×3, idle, a + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 87.6–100.9s (13.3s):** At 77.4 active gameplay and $560 are visible; by 87.6 the game-over/title screen reports $560. The transition is bounded by these samples. Subsequent inputs did not restart it.
  - Screenshots: [87.6s](../episodes/v2046-20261220_140355-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001752.jpg), [91.2s](../episodes/v2046-20261220_140355-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001824.jpg), [95.4s](../episodes/v2046-20261220_140355-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001908.jpg); actions: left mouse ×5.
  - Cause (unknown): not established.

### Visual summary

The initial Play screen was followed by active combat and score growth from $0 to $560. Several sampled stretches had no score increase despite confirmed repeated physical inputs; these are temporary stagnation, not proof that actions had no effect. Gameplay ended by the 87.6-second sample, followed by a persistent post-game screen while aim/fire inputs continued. Deterministic metrics report 15/15 strategic responses, zero failures, mean latency 4.616437924470907 s, p95/max 6.434205565019511 s; 15 findings averaging 33.46666666666667 words. Requested/observed input discrepancies are reported but physical input was confirmed; for example `1d19fc1f6f8e47fda444eecbb00abe51` omitted requested `a` and `left` while confirming some physical input. Available screenshot pairings and execution logs do not establish that any single discrepancy caused a score stall.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 33.5 words across 15 response(s).
- **Useful discoveries:** The title screen explicitly gives controls: WASD or arrow keys to move, mouse to aim/shoot. First gameplay samples show enemies and projectiles; score rises from $0 to $20 and later to $560. This supports active shooting and movement as useful, while successful progress varies over time. Findings in responses eb86e9102a8c46bd9c439d7131da6105, ec1d09e5d99e40a4a0ca157ffe6cd851, and later responses repeatedly associate aiming/firing with gains.
- **Redundant or stale information:** Repeated advice to continue aim-right/upright firing became stale after the game-over screen. Responses 79153e6199954bdc915220d776f4c6c6 and 53ddf2be32524749a00855702f74ca8f correctly identified the post-game screen, but recommended gameplay scripts instead of a restart action. Numerous intermediate aim/position claims were based on unreviewed request screenshots and should not be carried forward as verified.
- **Incorrect observations:** Response eb86e9102a8c46bd9c439d7131da6105 claims the player is bottom-left and that firing right earned $20; score change is supported, but the exact causal direction is not established by supplied screenshot/action data. Response 79153e6199954bdc915220d776f4c6c6 says the player died and game-over menu appeared; the reviewed screenshots establish the post-game screen and $560, but not the precise death cause. Multiple response histories mention screenshots outside reviewed_screenshot_ids; those descriptions are not independently visually verified here.
- **Useful knowledge retained across calls:** Later responses retain the broad idea that aiming and shooting can accompany score increases and eventually recognize the $560 post-game screen. However, the last responses did not translate that lifecycle recognition into an appropriate Play/restart input, and continued recommending fire scripts.
- **Recommended improvements:** Require every visual finding to name only reviewed screenshot IDs, separating direct observation from hypothesis. Track score deltas against adjacent samples and avoid interpreting correlation as aim-direction causation. At each strategic response, re-check lifecycle state before recommending actions; once the post-game screen is seen, prioritize clicking Play rather than repeating gameplay scripts. Use deterministic latency/discrepancy metrics verbatim and note that partial physical-input confirmation does not establish successful execution of every requested key/button.

### LLM-generated scripts

Proposed: 12; registered: 12; rejected: 0.
- `aim-right-fire`: left at (0.80, 0.50) for 300ms; selected by the CPU 30 time(s).
- `aim-upright-fire`: left at (0.70, 0.30) for 300ms; selected by the CPU 4 time(s).
- `aim-center-fire`: left at (0.50, 0.40) for 300ms; selected by the CPU 4 time(s).
- `move-right-fire`: d+left at (0.80, 0.50) for 400ms; selected by the CPU 12 time(s).
- `move-up-fire`: w+left at (0.60, 0.30) for 400ms; selected by the CPU 16 time(s).
- `aim-upright-fire-long`: left at (0.70, 0.30) for 400ms; selected by the CPU 46 time(s).
- `aim-center-fire-long`: left at (0.50, 0.40) for 400ms; selected by the CPU 20 time(s).
- `aim-up-fire-long`: left at (0.50, 0.20) for 400ms; selected by the CPU 0 time(s).
- `aim-left-fire`: left at (0.20, 0.50) for 300ms; selected by the CPU 3 time(s).
- `move-left-fire`: a+left at (0.50, 0.40) for 400ms; selected by the CPU 5 time(s).
- `aim-right-fire-continuous`: left at (0.80, 0.50) for 1000ms; selected by the CPU 29 time(s).
- `aim-upright-fire-continuous`: left at (0.70, 0.30) for 1000ms; selected by the CPU 22 time(s).

### Requested versus executed inputs

- At 1.6351815380039625s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.834171109017916s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.63386935798917s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.242501807981171s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.040701693971641s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.840700246975757s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.640530264005065s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.631166472972836s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.843911096977536s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.640355145966168s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.468494837987237s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.681418787979055s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.25888695998583s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 16.24754552100785s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 17.04918795201229s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.86163120198762s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 19.095087323978078s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 20.32226297399029s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.516976493992843s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 22.513900935009588s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 23.111461562977638s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 23.92505912098568s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.52458538900828s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 25.324278921005316s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 26.541150534991175s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 27.535563451005146s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 28.529771422967315s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 29.529958821018226s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 30.334330256970134s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.148619823972695s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 31.954861841979437s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.19126273400616s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 34.429918209963944s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.598713086976204s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 36.197850155003835s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 39.691669460968114s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 40.70786767301615s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 41.87823238701094s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.479062784987036s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.2931628950173s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 45.300218430988025s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.32766360999085s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.69382255797973s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 48.726274687971454s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 50.55749467399437s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.542187368962914s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 54.56883318797918s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 55.37234503100626s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 57.35455537697999s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.54840211098781s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 60.78541262098588s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 61.569098659965675s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 62.38972208200721s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 64.97966765298042s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 66.00455426896224s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.02633901196532s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 67.85105547000421s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 69.0527178409975s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 71.2326825420023s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.23912558000302s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 73.45822778699221s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 74.28429126401898s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.0786457050126s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.7177162040025s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 82.89618226600578s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.69533742999192s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 89.91159858001629s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 92.13445346598746s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 95.29295703797834s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 97.51218248996884s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2046-20261220_140355-gcastarter_r03_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.514713704197978/2.7485041960026138/2.7485041960026138 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=88.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~12.4s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~9.8s across 7 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~83.3s, death_or_restart ~12.4s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 13 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 2.514713704197978; p95 2.7485041960026138; max 2.7485041960026138 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 88.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Title screen shown initially, followed by Space start input and active play by the next sample.
  - Screenshots: [0.2s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): not established.
- **death_or_restart 53.6–57.8s (4.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [53.6s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001072.jpg), [57.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001156.jpg); actions: Space, idle, ArrowRight+Space, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 87.0–95.2s (8.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [87.0s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001740.jpg), [91.2s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001824.jpg), [95.2s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001904.jpg); actions: Space, idle ×2, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.4–5.4s (1.0s):** No physical input during a trace-marked visual-review interval. Samples bracket active play and score changes, but the displayed game can continue scoring without input; likely intentional idle strategy, not evidence of a stalled game.
  - Screenshots: [4.4s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000088.jpg), [8.6s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000172.jpg), [0.2s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (likely): not established.
- **no_input_active_gameplay 14.0–15.4s (1.4s):** Input-free interval in active play; score changes from 20 to 2 across surrounding samples, consistent with gameplay continuing and then a reset. This may reflect intentional waiting; screenshots do not show the whole interval.
  - Screenshots: [13.2s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000264.jpg), [17.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000356.jpg); actions: ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2, ArrowLeft ×4, ArrowDown+ArrowRight ×4, ArrowLeft+Space ×4, idle ×5, ArrowUp, Space ×2, ArrowDown+Space ×2, ArrowUp+Space ×2, ArrowDown.
  - Cause (unknown): not established.
- **no_input_active_gameplay 36.4–38.8s (2.4s):** Input-free interval is bracketed by active gameplay. Idle actions are explicitly requested and have no physical input; score remains visibly progressing in the surrounding run. Evidence fits intentional waiting/idle strategy rather than inactivity caused by a failure.
  - Screenshots: [39.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000796.jpg), [34.4s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000688.jpg); actions: ArrowLeft+Space ×3, Space ×4, ArrowUp ×3, ArrowDown ×3, idle ×6, ArrowLeft+ArrowUp ×2, ArrowRight ×2, ArrowLeft ×2, ArrowUp+Space ×2.
  - Cause (likely): not established.
- **no_input_active_gameplay 42.0–43.8s (1.8s):** No physical input while gameplay is bracketed by active samples. The score later resets, but no evidence establishes whether the interval was intentional or a lifecycle transition.
  - Screenshots: [44.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000896.jpg), [39.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000796.jpg), [49.0s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000980.jpg); actions: ArrowUp, Space ×2, idle ×5, ArrowLeft ×2, ArrowDown ×3, ArrowUp+Space ×2, ArrowLeft+Space ×2, ArrowDown+ArrowLeft ×2, ArrowDown+Space ×4, ArrowRight ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 49.0–50.0s (1.0s):** Input-free interval between active screenshots; score moves upward in the following sample, indicating play continued. Intentional idle is plausible.
  - Screenshots: [49.0s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000980.jpg), [53.6s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001072.jpg), [44.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000896.jpg); actions: ArrowLeft+Space ×3, ArrowDown+ArrowLeft ×4, ArrowDown+Space ×4, ArrowRight ×2, ArrowDown, Space ×2, idle ×5, ArrowDown+ArrowRight ×2, ArrowUp+Space ×2, ArrowRight+Space ×2, ArrowUp.
  - Cause (likely): not established.
- **no_input_active_gameplay 61.6–62.8s (1.2s):** Idle while active play is visually bracketed; score advances afterward. Appears intentional under the strategy to stay on line.
  - Screenshots: [61.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001236.jpg), [65.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001316.jpg), [57.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001156.jpg); actions: ArrowRight+ArrowUp ×7, ArrowRight ×2, ArrowDown ×5, Space ×2, idle ×6, ArrowUp ×3, ArrowDown+ArrowRight ×2, ArrowLeft+Space ×2.
  - Cause (likely): not established.
- **no_input_active_gameplay 67.2–68.2s (1.0s):** Input-free active interval; surrounding samples show continuing gameplay and score changes. Likely intentional waiting.
  - Screenshots: [65.8s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001316.jpg), [70.2s](../episodes/v2046-20261220_140355-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001404.jpg); actions: ArrowUp ×3, ArrowDown+ArrowRight ×2, ArrowDown ×6, Space ×3, idle ×4, ArrowLeft+Space ×2, ArrowLeft+ArrowUp ×2, ArrowUp+Space ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown+ArrowLeft ×2.
  - Cause (likely): not established.

### Visual summary

Gameplay repeatedly advanced while inputs were delivered, but runs were short and repeatedly ended. Several no-input/empty-key intervals appear consistent with the documented idle-on-line strategy; the screenshot samples do not support treating empty actions as stalled gameplay. Multiple requested key combinations also had deterministic execution discrepancies: requested keys were missing despite physical input being confirmed, so requested control intent cannot be assumed to have been fully applied. Strategic LLM had 15/15 responses, zero failures/timeouts, mean latency 2.514713704197978 s, p95 2.7485041960026138 s, max 2.7485041960026138 s.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: unknown execution af3e2c9aa91b4e028df4bba619bd8768 cited
- death_or_restart: unknown execution ffc6495a73904b74b25a2ea10f686a1b cited
- death_or_restart: unknown execution 6faa116a7c9244979a38c21c884f1d5e cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 39.3 words across 15 response(s).
- **Useful discoveries:** Response 8c46aa25f8c04ccf85f98ff300991a7e correctly extracted the on-line survival mechanic from supplied title/gameplay evidence. Later observed highscore 34 is visible at gga-1:off_line:1740; score progression is visible in gameplay samples.
- **Redundant or stale information:** Responses repeatedly carried forward nearly identical descriptions of staying on the line and avoiding orange squares, even after highscore information changed (e.g. from 20 in e10a985096734123849623436658f738 to 34 in 7ff7c06641574af3a544ae30f9cba1c9). Repeated idle recommendations became stale when the player was visibly displaced off-line in gga-1:off_line:444, gga-1:off_line:896, and gga-1:off_line:1572.
- **Incorrect observations:** The claim in 8c46aa25f8c04ccf85f98ff300991a7e that the current best strategy is to idle to maintain position is an assumption: idle does not itself hold the player on line, as shown by off-line positions in gga-1:off_line:444 and gga-1:off_line:896. Only listed/reviewed screenshot IDs can ground visual claims; unreviewed request screenshot IDs are not treated as independently inspected here.
- **Useful knowledge retained across calls:** Later responses retained the core mechanics and updated the reported highscore from 20 (e10a985096734123849623436658f738) to 34 (7ff7c06641574af3a544ae30f9cba1c9), showing partial carry-forward. However, the idle tactic persisted despite evidence of off-line player positions.
- **Recommended improvements:** Prompt the model to separate directly visible mechanics from strategic hypotheses, update confidence after each outcome, and reevaluate idle when the player is off-line. Preserve compact state deltas (current score/highscore, player position, lifecycle) instead of repeating long prior findings. When reviewing actions, compare requested signatures with confirmed physical feedback and report missing keys exactly; do not infer full key delivery from actual_input_confirmed alone.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.212498470034916s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.013604801031761s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8151427220436744s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412705273018219s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.212163650023285s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011470983037725s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.814892661001068s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.411777229048312s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.213854692992754s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.017011373012792s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.8146707820124s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.613496781035792s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.21328397502657s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.410673214995768s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.212706687045284s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 17.01498865603935s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 17.814420904032886s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 18.610207135032397s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.411856696999166s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 22.212349406036083s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.814782968023792s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.613365391036496s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 25.411006541049574s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 26.21016092901118s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 27.010659228020813s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.811529246042483s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.015564344008453s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.61591940902872s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.412579462048598s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.809976853022818s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 32.610369235044345s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 33.412473592034075s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 35.41683903004741s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.01385201502126s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.011147722019814s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 40.815436189004686s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 41.61344889202155s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.011120774026494s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 45.811032103025354s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 48.609524430998135s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 50.009876713040285s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.809645775996614s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.60995972104138s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 52.41299074701965s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 53.21774308604654s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.00928705901606s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.809965639025904s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.610441808996256s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.41391918301815s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.213507274049334s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.80845637700986s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.41043959604576s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.20937043504091s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.42003235500306s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.01262662204681s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 66.80800618202193s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 68.20873651502188s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.00980460603023s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 71.01284329703776s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.6163310300326s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 72.4143954620231s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 73.01013649103697s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 74.40983945503831s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.20842444401933s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 77.21257756801788s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 78.01209333603038s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.80836027301848s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 79.608141359s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.40835583902663s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 81.20797773601953s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 82.01314246101538s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.0118910780293s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 84.80731422104873s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 85.40786024200497s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.00851527700434s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 86.61130218504695s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.81168707000325s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.21133540000301s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.01180396700511s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 92.00794959702762s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.60763306700392s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 93.4082011510036s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 94.2088511690381s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.01085404702462s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.8105715640122s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.6080585430027s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.21175347699318s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 99.40754226001445s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
