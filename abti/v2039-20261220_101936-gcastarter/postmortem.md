# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist

Duration: 101.34s; visual review: `complete`.

### Trace metrics

Strategic LLM: 11 requests; 10 responses; latency mean/p95/max = 6.054201659810497/8.908556199981831/8.908556199981831 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=6; execution failures=0; confirmed requested/executed discrepancies=113.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~26.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.7s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~69.3s, death_or_restart ~26.6s, start_screen ~5.2s.
- **Trace candidates for visual confirmation:** 6 input-free; 17 repeated-action windows.
- **Strategic LLM latency:** mean 6.054201659810497; p95 8.908556199981831; max 8.908556199981831 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 6; execution 0; input discrepancies 113.

### Detected problems

- **start_screen 0.2–5.4s (5.2s):** Initial title screen with Play button before gameplay began. The supplied screenshot does not show a click on Play; gameplay is active by the next sample.
  - Screenshots: [0.2s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.4s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000108.jpg); actions: left mouse ×3, idle, a + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 68.6–95.2s (26.6s):** Completion screen appears after gameplay, showing congratulations and $340; it persists through multiple samples. This is a lifecycle transition, not an initial start screen.
  - Screenshots: [68.6s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001372.jpg), [72.6s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001452.jpg), [76.6s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001532.jpg); actions: a + left mouse ×2, s + left mouse, ArrowUp+a ×2.
  - Cause (confirmed): not established.
- **other 91.4–91.4s (0.0s):** Gameplay resumes with score reset to 0 after the completion screen; treat as a new run/lifecycle change, not a continuation of the $340 score.
  - Screenshots: [90.6s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001812.jpg), [95.2s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001904.jpg); actions: left mouse ×3.
  - Cause (confirmed): The screenshot shows gameplay resumed and score reset from the completed $340 screen to 0..
- **no_input_active_gameplay 99.6–101.3s (1.7s):** Trace ends with no input while active gameplay is visible at the prior sample and score remains 0. Could be an intentional stop/hold; the final interval is bounded by the episode end.
  - Screenshots: [99.8s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg), [95.2s](../episodes/v2039-20261220_101936-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001904.jpg); actions: ArrowUp+a ×2, a + left mouse ×4, d + left mouse ×2, ArrowRight+ArrowUp ×2, left mouse ×5.
  - Cause (unknown): not established.

### Visual summary

The first title screen transitions into active play, with score progressing from 0 to 340 despite intermittent firing/movement sequences and several short score plateaus. The game then reaches a congratulations screen and later resumes gameplay with score reset to 0. Deterministic metrics report 11 strategic requests, 10 responses, one unanswered request, mean latency 6.054201659810497 s, p95 8.908556199981831 s, and max 8.908556199981831 s. Script validation failed six times; execution failures were zero. Requested-versus-confirmed physical input showed many missing requested keys/buttons, including missing left-button feedback in numerous executions, while actual input was confirmed. These are trace discrepancies, but the screenshots show repeated score gains, so they do not establish an overall failure to act.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 39; registered: 33; rejected: 6.
- `aim_right_fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 3 time(s).
- `aim_up_fire`: left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `aim_down_fire`: left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `aim_left_fire`: left at (0.10, 0.50) for 200ms; selected by the CPU 3 time(s).
- `d_aim_right_fire`: d+left at (0.90, 0.50) for 200ms; selected by the CPU 12 time(s).
- `s_aim_down_fire`: s+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `w_aim_up_fire`: w+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `a_aim_left_fire`: a+left at (0.10, 0.50) for 200ms; selected by the CPU 3 time(s).
- `aim_up_right_fire`: left at (0.80, 0.20) for 200ms; selected by the CPU 9 time(s).
- `aim_down_right_fire`: left at (0.80, 0.80) for 200ms; selected by the CPU 6 time(s).
- `w_aim_up_right_fire`: w+left at (0.80, 0.20) for 200ms; selected by the CPU 3 time(s).
- `s_aim_down_right_fire`: s+left at (0.80, 0.80) for 200ms; selected by the CPU 3 time(s).
- `a_left_fire`: a+left at (0.10, 0.50) for 200ms; selected by the CPU 3 time(s).
- `w_aim_left_fire`: w+left at (0.20, 0.10) for 200ms; selected by the CPU 3 time(s).
- `s_aim_left_fire`: s+left at (0.20, 0.90) for 200ms; selected by the CPU 3 time(s).
- `a_aim_up_fire`: a+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `a_aim_down_fire`: a+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `w_aim_center_fire`: w+left at (0.50, 0.20) for 200ms; selected by the CPU 3 time(s).
- `s_aim_center_fire`: s+left at (0.50, 0.80) for 200ms; selected by the CPU 3 time(s).
- `d_aim_up_fire`: d+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `d_aim_down_fire`: d+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `w_aim_down_right_fire`: w+left at (0.80, 0.90) for 200ms; selected by the CPU 3 time(s).
- `d_aim_top_fire`: d+left at (0.80, 0.10) for 200ms; selected by the CPU 12 time(s).
- `d_aim_bottom_fire`: d+left at (0.80, 0.90) for 200ms; selected by the CPU 21 time(s).
- `a_aim_top_fire`: a+left at (0.20, 0.10) for 200ms; selected by the CPU 21 time(s).
- `a_aim_bottom_fire`: a+left at (0.20, 0.90) for 200ms; selected by the CPU 13 time(s).
- `w_aim_top_fire`: w+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `s_aim_bottom_fire`: s+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `d_aim_center_fire`: d+left at (0.80, 0.50) for 200ms; selected by the CPU 3 time(s).
- `d_aim_up_right_fire`: d+left at (0.80, 0.20) for 200ms; selected by the CPU 3 time(s).
- `d_aim_down_right_fire`: d+left at (0.80, 0.80) for 200ms; selected by the CPU 3 time(s).
- `a_aim_center_fire`: a+left at (0.20, 0.50) for 200ms; selected by the CPU 3 time(s).
- `s_aim_up_right_fire`: s+left at (0.80, 0.20) for 200ms; selected by the CPU 3 time(s).

### Requested versus executed inputs

- At 1.5994298430159688s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.601055756036658s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.4034651450347155s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.395507762033958s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.224971822986845s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 8.023553214035928s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.820077951997519s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.464401894016191s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.668325077043846s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.474955337005667s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.24480638600653s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 13.842781187035143s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 14.444443210028112s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 15.0446052380139s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 15.644727129023522s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 16.242677905014716s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 16.844100618036464s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.444720845029224s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 18.446411003998946s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 19.045604120998178s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 19.65854000899708s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 20.48566063400358s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 21.28084546199534s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.071618557034526s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 23.722727695014328s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 24.54097939800704s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 25.33081634400878s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 25.928037577017676s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 26.527575107989833s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 27.12849934201222s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.72792847902747s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.326405489002354s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 28.928197582019493s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 29.726798209012486s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 30.929343293013517s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 31.74873920099344s: missing keys ['ArrowUp', 'd'], missing buttons [], wheel mismatch=False.
- At 32.561271473008674s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 33.37609659903683s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 33.995625901035964s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 35.227297024044674s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 36.04946629703045s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 37.27516837301664s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 38.101534724992234s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 38.90822159900563s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 39.67573966702912s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 40.277642805012874s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.87677665404044s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 41.47589137603063s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 42.47936107398709s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 43.07717732898891s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 43.680279536987655s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 44.313421842991374s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 44.92491904099006s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 45.54320853203535s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 46.153144960000645s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 46.76863238902297s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 47.390265956986696s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 48.00904489599634s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 48.82233895099489s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 49.61314737104112s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 50.19337897899095s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 50.79648681601975s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 51.392162439005915s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 51.99203199503245s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 52.59215185104404s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 53.193506265000906s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 53.79292618698673s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 54.79052210104419s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 55.393530739995185s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 57.470152835012414s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 58.08200588700129s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 59.303674686991144s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 61.329635005036835s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 61.936198085022625s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 62.54121951002162s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 63.33377664803993s: missing keys ['ArrowLeft', 'w'], missing buttons [], wheel mismatch=False.
- At 63.90971726604039s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 64.50903442199342s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 65.10817435500212s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 65.70801659603603s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 66.71186403103638s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 67.31177613203181s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 67.91175301600015s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 68.5541138810222s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 69.14716670499183s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 69.76231496001128s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 70.38832550903317s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 71.99261658999603s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 72.99446916702436s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 73.59309782698983s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 74.23414113704348s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 75.0553284700145s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 75.84840788302245s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 76.43687339301687s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 77.26274739403743s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 77.83043001499027s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 78.82791658199858s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 79.42741469299654s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 80.03284680499928s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 83.62674349203007s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 84.22453412599862s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 87.07591546600452s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.44425272603985s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 90.04223757301224s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 92.673225629027s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.
- At 93.4887689690222s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 94.2835826210212s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 95.07933091802988s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 95.65472907898948s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 96.25642023299588s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 97.45410717703635s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.69551198603585s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 99.49149797699647s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.

## off_line — v2039-20261220_101936-gcastarter_r01_02_off_line

Duration: 100.15s; visual review: `complete`.

### Trace metrics

Strategic LLM: 16 requests; 16 responses; latency mean/p95/max = 2.7047786908151465/3.05048233497655/3.05048233497655 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=86.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~9.4s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~86.4s, death_or_restart ~9.4s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 16 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 2.7047786908151465; p95 3.05048233497655; max 3.05048233497655 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 86.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Title/instruction screen precedes gameplay; a confirmed Space press is followed by active gameplay in the next sample.
  - Screenshots: [0.2s](../episodes/v2039-20261220_101936-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2039-20261220_101936-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 17.8–22.6s (4.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [17.8s](../episodes/v2039-20261220_101936-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000356.jpg), [22.6s](../episodes/v2039-20261220_101936-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000452.jpg); actions: idle ×2, ArrowLeft+Space ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 27.0–31.6s (4.6s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [27.0s](../episodes/v2039-20261220_101936-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000540.jpg), [31.6s](../episodes/v2039-20261220_101936-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000632.jpg); actions: idle ×3, ArrowDown+ArrowRight, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

The episode starts on an OFF LINE title screen, then repeatedly enters active gameplay and returns to the restart/title screen at approximately 17.8 s and 27.0 s. Screens show score changes and player movement throughout active runs, so repeated empty-input chunks cannot be labeled as repeated actions with no visible result. Brief gaps without confirmed physical input occur during active play, but are short and do not establish a gameplay failure. Deterministic metrics report 16/16 strategic requests answered, mean latency 2.7048 s, p95/max 3.0505 s, and no validation or execution failures. Requested-versus-observed input discrepancies are recorded for many executions, but physical input is confirmed in each listed discrepancy; the discrepancy establishes missing requested keys, not a complete absence of input.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.214319717953913s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.01314088399522s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8125711729517207s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.413342522981111s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.213546985003632s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.016242271987721s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.817904319963418s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 10.012239007977769s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.813066367991269s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 12.818393161986023s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 13.614435136958491s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 14.41462767397752s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 16.6120139840059s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 18.613890726992395s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.415537250984926s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.21658009197563s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.611312998982612s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.41827210597694s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.216270579956472s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.015647872001864s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.219952237966936s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.610580524953548s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 29.412015799956862s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.212916802964173s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.017221180954948s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.81720058695646s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 32.020061618997715s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 34.411780794966035s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 35.21064019796904s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 35.812316711992025s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.61395785299828s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.61209292698186s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 40.010238118993584s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.811537394998595s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 42.815991748007946s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 43.61376895295689s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 44.4162891729502s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 46.610397872980684s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.40995090699289s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 48.21106747200247s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 49.01210985297803s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.0103873249609s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 52.41228217899334s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.21098216396058s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.01098791597178s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.81386722798925s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.61276375496527s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 56.612703208986204s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.01178003696259s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 58.81530162197305s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 60.81514255498769s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 61.61477167200064s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 62.213665006973315s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 62.41987123695435s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.01010213996051s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.41154992597876s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 66.21137882798212s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 68.2138253049925s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 69.80978243495338s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 70.60996900999453s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 71.410278972995s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.21120770095149s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 73.0124164839508s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.8120452889707s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 74.60903800697997s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 77.4092108089826s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.2090807929635s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 79.01306320697768s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 81.81029513897374s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 82.61025945900474s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 83.40970487496816s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 84.21131886396324s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 86.21361545997206s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 87.01073794299737s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 88.40833964396734s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.20932621398242s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 89.41281243396224s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.01149540796177s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 91.81163303198991s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.61305220500799s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.40887788299005s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.61216128000524s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 96.00906620098976s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 96.8099267979851s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 98.80807907198323s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 99.4077161650057s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
