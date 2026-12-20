# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist

Duration: 101.33s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 1 responses; latency mean/p95/max = 27.514343011949677/27.514343011949677/27.514343011949677 s; failed=2, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~6.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~3.9s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~16.2s across 2 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~90.4s, death_or_restart ~3.9s, start_screen ~6.8s.
- **Trace candidates for visual confirmation:** 6 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 27.514343011949677; p95 27.514343011949677; max 27.514343011949677 seconds.
- **Strategic LLM response errors:** failed 2; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.2–7.0s (6.8s):** Title screen persisted despite initial inputs; gameplay only appears by the next sample at 7.0s. Requested ArrowUp and ArrowLeft were absent from confirmed observed input, while clicks were confirmed, but the Play button was not activated in the sampled frames.
  - Screenshots: [0.2s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [2.8s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000056.jpg), [7.0s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000140.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, idle.
  - Cause (unknown): not established.
- **death_or_restart 97.4–101.3s (3.9s):** Gameplay ended and the title/result screen appeared, showing congratulations and $490 earned. This is a completed-run lifecycle screen, not a pre-game start screen.
  - Screenshots: [97.4s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001948.jpg), [99.8s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg); actions: d + left mouse, w + left mouse, left mouse, d, d+w.
  - Cause (confirmed): Run completed with $490 earned; result text and return to title screen are visible..
- **no_input_active_gameplay 20.2–21.2s (1.0s):** Brief input-free gameplay interval; score is steady at 40 across nearby samples. Could be intentional waiting; surrounding gameplay shows continuing action and subsequent movement, so no specific failure is established.
  - Screenshots: [22.2s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000444.jpg), [18.0s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000360.jpg), [26.0s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000520.jpg); actions: left mouse ×14, s + left mouse, ArrowRight+ArrowUp, w + left mouse, idle, d + left mouse, ArrowDown+ArrowRight, ArrowLeft, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **no_input_active_gameplay 79.0–94.2s (15.2s):** Long input-free interval during active gameplay. Score stays at 490 in later samples, although movement/combat continues visually; the supplied evidence does not establish whether this was intentional or ineffective.
  - Screenshots: [77.8s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001556.jpg), [97.4s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001948.jpg), [74.4s](../episodes/v2026-20261220_075828-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001488.jpg); actions: left mouse ×8, s + left mouse ×2, idle, d + left mouse ×2, d+w, ArrowRight+w, ArrowLeft+a, w + left mouse.
  - Cause (unknown): not established.

### Visual summary

The game remained at its title screen through 2.8s, then entered active gameplay by 7.0s. Score advanced to $490; the 51-action left-click repeat candidate produced visible score gains across the run and is not a no-result problem. A 15.2s input-free period occurred late in active gameplay while score was already steady, but intent is uncertain. The run completed and returned to a result/title screen. Deterministic metrics report 3 strategic requests, 1 response, 2 failures, and 27.514343011949677s mean/p95/max latency for the single response; execution discrepancies are supplied but do not establish a cause for the initial screen.

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `burst-fire-right-column`: left at (0.87, 0.30) for 600ms; selected by the CPU 0 time(s).
- `approach-fire-right-column`: d+left at (0.80, 0.40) for 500ms; selected by the CPU 0 time(s).
- `reposition-left-fire-left`: a+left at (0.20, 0.50) for 400ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 0.4205416500335559s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 0.8192517359857447s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.2210814789868891s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 1.617458414984867s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.0186059970292263s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.6764994810218923s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.0550537690287456s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 3.4522309679887258s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.850525062996894s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.267526326992083s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2026-20261220_075828-gcastarter_r01_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 23.29315322965461/24.2887963699759/24.2887963699759 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=92.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~74.3s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~20.8s, death_or_restart ~74.3s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 41 input-free; 13 repeated-action windows.
- **Strategic LLM latency:** mean 23.29315322965461; p95 24.2887963699759; max 24.2887963699759 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 92.

### Detected problems

- **start_screen 0.2–5.0s (4.8s):** Initial OFF LINE title/start screen. Space was pressed, but the first sampled screen remains the title; gameplay begins by the next sample.
  - Screenshots: [0.2s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [5.0s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000100.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, ArrowLeft, Space.
  - Cause (unknown): not established.
- **death_or_restart 5.0–10.2s (5.2s):** After gameplay at 5.0s, the title/restart screen is visible again at 10.2s with score 3. This restart state persists at 15.6s; the 15.6s sample reports score 15, indicating another completed play cycle before returning to title.
  - Screenshots: [5.0s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000100.jpg), [10.2s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000204.jpg); actions: ArrowUp, ArrowDown+ArrowLeft, ArrowRight+ArrowUp, Space, idle.
  - Cause (unknown): not established.
- **death_or_restart 15.6–40.2s (24.6s):** Title/restart screen with score 15 persists across samples despite repeated directional inputs and confirmed physical feedback in intervals. No score, objective, or player-position changes are visible on these title screens, so this is not classified as repeated gameplay actions without result.
  - Screenshots: [15.6s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000312.jpg), [19.4s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000388.jpg), [23.0s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000460.jpg); actions: ArrowRight, idle ×3, ArrowDown+Space.
  - Cause (unknown): not established.
- **death_or_restart 46.0–82.8s (36.8s):** Gameplay at 40.2s is followed by a title/restart screen at 46.0s, with score 27. Directional and Space inputs occurred between the samples, but the sources do not establish which caused the lifecycle transition.
  - Screenshots: [46.0s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000920.jpg), [49.6s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000992.jpg), [55.4s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001108.jpg); actions: ArrowRight, idle ×3, Space.
  - Cause (unknown): not established.
- **death_or_restart 92.4–100.1s (7.7s):** Title/restart screen with current score 26 persists through the end. Inputs were mostly absent or discrepant; these are lifecycle screens, not an active-gameplay no-input interval.
  - Screenshots: [92.4s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001848.jpg), [96.2s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001924.jpg), [99.8s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001996.jpg); actions: idle ×3, ArrowDown, ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 10.2–11.8s (1.6s):** This trace gap overlaps the active-gameplay sample at 10.2s. It may be intentional idle time or a game transition; later title evidence means it cannot be identified as an input failure.
  - Screenshots: [10.2s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000204.jpg), [15.6s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000312.jpg), [5.0s](../episodes/v2026-20261220_075828-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000100.jpg); actions: ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowRight+ArrowUp, ArrowRight+Space, ArrowLeft, idle ×6, Space ×2, ArrowDown ×2, ArrowDown+ArrowRight ×2, ArrowLeft+ArrowUp, ArrowRight.
  - Cause (unknown): not established.

### Visual summary

The episode shows an initial title, three short gameplay runs, and long spans on restart/title screens. The clearly visible gameplay interval from 82.8–88.8s makes substantial progress (score 2 to 26), so it is not ineffective. Title persistence dominates the sampled trace, but the evidence does not confirm why inputs failed to leave those screens. Deterministic trace metrics report 3/3 strategic responses, no script validation or execution failures, and 136 confirmed physical-input observations; many individual requested keys are nonetheless listed as missing in discrepancy records. The exact strategic latency metrics are mean 23.29315322965461s, p95 24.2887963699759s, max 24.2887963699759s.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `cpu-line-up-400ms`: ArrowUp for 400ms; selected by the CPU 4 time(s).
- `cpu-line-down-400ms`: ArrowDown for 400ms; selected by the CPU 4 time(s).
- `cpu-line-bank-600ms`: idle for 600ms; selected by the CPU 4 time(s).
- `restart-space-settle`: Space for 100ms; idle for 400ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 4.015365001978353s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.415671063994523s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.8170284099760465s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.415936569974292s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 14.816063213977031s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.218415146984626s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 15.617044881975744s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.81600127700949s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.216958751960192s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 17.6170984620112s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 18.816658459953032s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 19.216350418981165s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 19.617164474970195s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 20.81933194800513s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.216785895987414s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.61645228799898s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 22.816469603974838s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.21641195297707s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.615951426967513s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.21663085295586s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.61587671499001s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.817220200959127s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.216481852985453s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 29.615854612959083s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.817725548986346s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.21878980495967s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.61613496899372s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.81659171998035s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 33.21647683199262s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.61683365999488s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 34.81464638700709s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.213652108970564s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 35.6142417229712s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 43.61583983997116s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.01554763998138s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 45.215733952994924s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 45.61613129696343s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 46.016145061003044s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 47.21533364098286s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.61541618400952s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 48.01504196895985s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 49.21598257898586s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.6158449180075s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 50.01554726698669s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.2159590239753s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.61534155200934s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.01582530798623s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 55.616531604959164s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 56.01565270300489s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.21557176497299s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.61577202798799s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 58.0153002209845s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.21625658898847s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.61511151801096s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 60.01567284896737s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 61.2163396049873s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.617064212972764s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 62.01502903999062s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.215757921978366s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.615691374987364s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.01569184398977s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 67.21248865395319s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.61341453995556s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.01327135897009s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 69.21298218896845s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.6129442959791s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 70.01986480498454s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.21616437198827s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.61873901297804s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 72.01402984099695s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 73.21456621098332s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.61435181600973s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 74.0147418769775s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 75.2143992370111s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.6156627269811s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.01462335296674s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 82.0145377109875s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 89.01379383198218s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.41458180896007s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 89.8145189989591s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 91.01510320900707s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 91.41519515996333s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.81255559198325s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.0124032300082s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 93.41159607400186s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 93.81144782196498s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.01254249096382s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 95.41167732398026s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.81153271096991s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.01210817496758s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 97.41186115797609s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.811264998978s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
