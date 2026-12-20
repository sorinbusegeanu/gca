# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2033-20261220_090309-gcastarter_r01_01_asteroid_capitalist

Duration: 100.89s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 6 responses; latency mean/p95/max = 8.60356709100112/18.121495831001084/18.121495831001084 s; failed=1, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=1; execution failures=0; confirmed requested/executed discrepancies=55.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~6.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~42.9s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~51.8s, death_or_restart ~42.9s, start_screen ~6.0s.
- **Trace candidates for visual confirmation:** 3 input-free; 20 repeated-action windows.
- **Strategic LLM latency:** mean 8.60356709100112; p95 18.121495831001084; max 18.121495831001084 seconds.
- **Strategic LLM response errors:** failed 1; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 1; execution 0; input discrepancies 55.

### Detected problems

- **start_screen 0.2–6.2s (6.0s):** Initial title/instructions screen precedes active play; a brief left-click was issued but the next sample does not bound the exact transition time.
  - Screenshots: [0.2s](../episodes/v2033-20261220_090309-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.2s](../episodes/v2033-20261220_090309-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000124.jpg); actions: left mouse ×2, idle, a + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 58.0–100.9s (42.9s):** By the later sample the run has ended and the completed-run title is displayed with score 630. The transition from active play is bounded by these screenshots; repeated left-click actions during the interval did not restart the game in the sampled state.
  - Screenshots: [58.0s](../episodes/v2033-20261220_090309-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001160.jpg), [61.6s](../episodes/v2033-20261220_090309-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001232.jpg), [65.0s](../episodes/v2033-20261220_090309-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001300.jpg); actions: w + left mouse, left mouse ×4.
  - Cause (unknown): not established.

### Visual summary

The run progressed from the initial title to active play and earned 630 points before the completed-run screen appeared. Long gameplay periods include repeated clicks and movement inputs with score gains, so they are not classified as repeated actions without results. The first 6.2 seconds show score 0 despite clicks, but the interval is approximate and contains omitted actions. Post-completion clicks leave the title/result screen unchanged. Deterministic metrics: strategic LLM 7 requests, 6 responses, 1 failed (HTTP 502); response latency count 6, mean 8.60356709100112 s, p95/max 18.121495831001084 s. Script validation failures: 1 rejected script ID dodge-down-fire-aim-right; execution failures: 0. Physical input was confirmed, but multiple requests had missing keys/buttons as detailed in the supplied discrepancy metrics.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 37; registered: 36; rejected: 1.
- `aim-right-fire-hold`: left at (0.80, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `aim-up-fire-hold`: left at (0.50, 0.20) for 1000ms; selected by the CPU 11 time(s).
- `aim-down-fire-hold`: left at (0.50, 0.80) for 1000ms; selected by the CPU 11 time(s).
- `aim-left-fire-hold`: left at (0.20, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `move-right-fire-aim-up`: d+left at (0.50, 0.20) for 1000ms; selected by the CPU 11 time(s).
- `move-up-fire-aim-right`: w+left at (0.80, 0.50) for 1000ms; selected by the CPU 22 time(s).
- `move-left-fire-aim-right`: a+left at (0.80, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `move-down-fire-aim-up`: s+left at (0.50, 0.20) for 1000ms; selected by the CPU 11 time(s).
- `aim-enemy-cluster-fire`: left at (0.75, 0.30) for 1000ms; selected by the CPU 66 time(s).
- `aim-enemy-spread-fire`: left at (0.80, 0.60) for 1000ms; selected by the CPU 11 time(s).
- `retreat-left-fire-back`: a+left at (0.80, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `advance-right-fire-forward`: d+left at (0.80, 0.50) for 1000ms; selected by the CPU 22 time(s).
- `dodge-up-fire-sweep`: w+left at (0.50, 0.20) for 1000ms; selected by the CPU 22 time(s).
- `dodge-down-fire-sweep`: s+left at (0.50, 0.80) for 1000ms; selected by the CPU 0 time(s).
- `rapid-fire-center`: left at (0.50, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `rapid-fire-upper-right`: left at (0.75, 0.25) for 1000ms; selected by the CPU 0 time(s).
- `rapid-fire-lower-right`: left at (0.75, 0.75) for 1000ms; selected by the CPU 0 time(s).
- `rapid-fire-upper-left`: left at (0.25, 0.25) for 1000ms; selected by the CPU 0 time(s).
- `rapid-fire-lower-left`: left at (0.25, 0.75) for 1000ms; selected by the CPU 0 time(s).
- `move-right-aim-upward-diagonal`: d+left at (0.70, 0.30) for 1000ms; selected by the CPU 0 time(s).
- `move-up-aim-rightward-diagonal`: w+left at (0.70, 0.30) for 1000ms; selected by the CPU 0 time(s).
- `move-left-aim-downward-diagonal`: a+left at (0.30, 0.70) for 1000ms; selected by the CPU 0 time(s).
- `move-down-aim-leftward-diagonal`: s+left at (0.30, 0.70) for 1000ms; selected by the CPU 0 time(s).
- `hover-fire-aim-enemies`: left at (0.60, 0.40) for 1000ms; selected by the CPU 0 time(s).
- `strafe-right-fire-aim-left`: d+left at (0.20, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `strafe-left-fire-aim-right`: a+left at (0.80, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `climb-fire-aim-down`: w+left at (0.50, 0.80) for 1000ms; selected by the CPU 0 time(s).
- `descend-fire-aim-up`: s+left at (0.50, 0.20) for 1000ms; selected by the CPU 0 time(s).
- `burst-fire-upper`: left at (0.50, 0.10) for 1000ms; selected by the CPU 0 time(s).
- `burst-fire-lower`: left at (0.50, 0.90) for 1000ms; selected by the CPU 0 time(s).
- `sustain-left-fire-aim-right`: a+left at (0.80, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `sustain-up-fire-aim-right`: w+left at (0.80, 0.50) for 1000ms; selected by the CPU 22 time(s).
- `aim-up-right-fire-hold`: left at (0.75, 0.25) for 1000ms; selected by the CPU 11 time(s).
- `aim-center-fire-hold`: left at (0.50, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `dodge-left-fire-aim-right`: a+left at (0.80, 0.50) for 1000ms; selected by the CPU 11 time(s).
- `dodge-down-fire-aim-right`: s+left at (0.80, 0.50) for 1000ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.6128524130326696s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.8164800640079193s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.613450269040186s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.213153554999735s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.017581995052751s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.817949569027405s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.61171099403873s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.206620115030091s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.40636263100896s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.219920370029286s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.03169308800716s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.252795536012854s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.068075663002674s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.53928186604753s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 18.33546098903753s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.149378662055824s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.979084173042793s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 20.791252739029005s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.404409144015517s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 23.036288344999775s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 24.27293641300639s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 25.09107289504027s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 26.76988778600935s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.583337375021074s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.367923145007808s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.967560630000662s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 29.560742150002625s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 31.75406629103236s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 33.970140509016346s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.19067610404454s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.403033726033755s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.625222759030294s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 42.842987823009025s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 45.03262157400604s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 47.24939957400784s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 49.46917346504051s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 51.65562747605145s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.8794567680452s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 56.07223801704822s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 58.255511125025805s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 60.454541805025656s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 62.672070919012185s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 64.87954291701317s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 67.07449509104481s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 68.27301350404741s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 70.47264014900429s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.70853570604231s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 74.92878970102174s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 77.1345680730301s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 79.32277066505048s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 81.5222104890272s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.74502131005283s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 85.92597879504319s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 88.12226948002353s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 98.52215394499945s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2033-20261220_090309-gcastarter_r01_02_off_line

Duration: 100.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 4.385689317256038/10.755338285001926/10.755338285001926 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=3; execution failures=0; confirmed requested/executed discrepancies=27.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~8.2s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~87.1s, death_or_restart ~8.2s, start_screen ~4.6s.
- **Trace candidates for visual confirmation:** 3 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 4.385689317256038; p95 10.755338285001926; max 10.755338285001926 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 3; execution 0; input discrepancies 27.

### Detected problems

- **start_screen 0.2–4.8s (4.6s):** Initial title screen says “press space to start.” Space was physically observed, and the next screenshot shows active gameplay; requested action signature Space matches confirmed held-key feedback.
  - Screenshots: [0.2s](../episodes/v2033-20261220_090309-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.8s](../episodes/v2033-20261220_090309-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000096.jpg); actions: idle ×3, ArrowDown+ArrowLeft ×2.
  - Cause (confirmed): Initial title screen before gameplay; Space input is confirmed and gameplay follows..
- **death_or_restart 14.4–18.6s (4.2s):** Title/restart screen appears after active gameplay with score/high score 20.
  - Screenshots: [14.4s](../episodes/v2033-20261220_090309-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000288.jpg), [18.6s](../episodes/v2033-20261220_090309-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000372.jpg); actions: ArrowRight ×2, Space, idle, ArrowLeft.
  - Cause (confirmed): Lifecycle changed from active gameplay to the title/restart screen; the screenshot directly establishes the restart state, not why the run ended..
- **death_or_restart 45.0–49.0s (4.0s):** Title/restart screen at 45.0 s follows active gameplay; by 49.0 s another run is active. The interval includes a no-physical-input observation at 45.0 s, while the next interval screenshot shows renewed gameplay; do not treat the full interval as active no-input play.
  - Screenshots: [45.0s](../episodes/v2033-20261220_090309-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000900.jpg), [49.0s](../episodes/v2033-20261220_090309-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000980.jpg); actions: idle, ArrowUp ×4.
  - Cause (confirmed): Title/restart state is visible at 45.0 s; a new active run is visible at 49.0 s..

### Visual summary

Several runs were visibly active and repeatedly earned score; title/restart screens occurred at 14.4 s and 45.0 s. Long repeated-direction periods are identifiable, but sampled gameplay shows score and/or player/lifecycle changes, so they are not no-visible-result episodes. The listed trace no-input intervals (4.2–5.4, 49.8–51.4, 64.0–65.8 s) do not have supplied screenshots tightly bracketing them in active play and are not classified as confirmed input-free gameplay. Deterministic metrics report 8/8 strategic responses, mean latency 4.385689317256038 s, p95/max 10.755338285001926 s, three rejected scripts, and zero execution failures.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 31; registered: 28; rejected: 3.
- `nav_vertical_up`: ArrowUp for 150ms; selected by the CPU 2 time(s).
- `nav_vertical_down`: ArrowDown for 150ms; selected by the CPU 2 time(s).
- `nav_horizontal_right`: ArrowRight for 150ms; selected by the CPU 2 time(s).
- `nav_horizontal_left`: ArrowLeft for 150ms; selected by the CPU 2 time(s).
- `nav_diag_up_right`: ArrowUp+ArrowRight for 150ms; selected by the CPU 2 time(s).
- `nav_diag_down_right`: ArrowDown+ArrowRight for 150ms; selected by the CPU 2 time(s).
- `nav_diag_up_left`: ArrowUp+ArrowLeft for 150ms; selected by the CPU 2 time(s).
- `nav_diag_down_left`: ArrowDown+ArrowLeft for 150ms; selected by the CPU 2 time(s).
- `line_follow_up_1s`: ArrowUp for 1000ms; selected by the CPU 12 time(s).
- `line_follow_up_2s`: ArrowUp for 2000ms; selected by the CPU 43 time(s).
- `line_follow_up_3s`: ArrowUp for 3000ms; selected by the CPU 31 time(s).
- `line_follow_up_5s`: ArrowUp for 5000ms; selected by the CPU 0 time(s).
- `line_follow_up_8s`: ArrowUp for 8000ms; selected by the CPU 0 time(s).
- `line_follow_up_10s`: ArrowUp for 10000ms; selected by the CPU 0 time(s).
- `line_follow_down_1s`: ArrowDown for 1000ms; selected by the CPU 0 time(s).
- `line_follow_down_2s`: ArrowDown for 2000ms; selected by the CPU 0 time(s).
- `line_follow_down_5s`: ArrowDown for 5000ms; selected by the CPU 0 time(s).
- `line_follow_down_10s`: ArrowDown for 10000ms; selected by the CPU 0 time(s).
- `line_follow_up_4s`: ArrowUp for 4000ms; selected by the CPU 0 time(s).
- `line_follow_up_6s`: ArrowUp for 6000ms; selected by the CPU 0 time(s).
- `line_follow_up_7s`: ArrowUp for 7000ms; selected by the CPU 0 time(s).
- `line_follow_up_9s`: ArrowUp for 9000ms; selected by the CPU 0 time(s).
- `line_follow_down_3s`: ArrowDown for 3000ms; selected by the CPU 0 time(s).
- `line_follow_down_4s`: ArrowDown for 4000ms; selected by the CPU 0 time(s).
- `line_follow_down_6s`: ArrowDown for 6000ms; selected by the CPU 0 time(s).
- `line_follow_down_7s`: ArrowDown for 7000ms; selected by the CPU 0 time(s).
- `line_follow_down_8s`: ArrowDown for 8000ms; selected by the CPU 0 time(s).
- `line_follow_down_9s`: ArrowDown for 9000ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.212572471005842s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0123494109720923s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.81282969500171s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412302181997802s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.211665901006199s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011879729980137s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.8148169060004875s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.411905354994815s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.213281227974221s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.01553456299007s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.814291551010683s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.614034755970351s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.219045071979053s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.41192693298217s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.011987293022685s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 24.41565737698693s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 25.213742538995575s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 26.01374217000557s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 29.21447101002559s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 30.015232868026942s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.21836375602288s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 31.209759794001002s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 33.811078650993295s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.01061174500501s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.41048989497358s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.61517517600441s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 84.21203523798613s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
