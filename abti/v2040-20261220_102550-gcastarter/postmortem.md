# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2040-20261220_102550-gcastarter_r01_01_asteroid_capitalist

Duration: 100.88s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 7.035790231419794/13.18608710198896/13.18608710198896 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=1; execution failures=0; confirmed requested/executed discrepancies=84.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~29.1s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~67.0s, death_or_restart ~29.1s, start_screen ~4.6s.
- **Trace candidates for visual confirmation:** 6 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 7.035790231419794; p95 13.18608710198896; max 13.18608710198896 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 1; execution 0; input discrepancies 84.

### Detected problems

- **start_screen 0.2–4.8s (4.6s):** Episode begins on the title/instructions screen. A brief left-click is supplied; gameplay is active by the next sample. The click is not shown to be on Play, so the precise activation cause is unconfirmed.
  - Screenshots: [0.2s](../episodes/v2040-20261220_102550-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [4.8s](../episodes/v2040-20261220_102550-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000096.jpg); actions: left mouse, idle, a + left mouse, s + left mouse ×2.
  - Cause (unknown): not established.
- **death_or_restart 71.8–100.9s (29.1s):** The game transitions from active play to its completed-run reward/title screen by 71.8s; it remains there through episode end. This is a post-game lifecycle screen, not a start screen or active-play pause.
  - Screenshots: [71.8s](../episodes/v2040-20261220_102550-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001436.jpg), [75.6s](../episodes/v2040-20261220_102550-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001512.jpg), [85.2s](../episodes/v2040-20261220_102550-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001704.jpg); actions: ArrowLeft+w, w + left mouse ×4.
  - Cause (confirmed): Gameplay ended and the screen reports congratulations and $380 earned..

### Visual summary

The episode starts at the title screen, enters gameplay by 4.8s, and earns $380 before the completed-run title/reward screen appears by 71.8s. Score changes repeatedly during play, so the candidate repeated-action periods cannot be called no-result. The trace reports model latency mean 7.035790231419794s, p95 13.18608710198896s, max 13.18608710198896s (7/7 responses); one script validation failure rejected move_down_aim_upright_fire. Requested inputs often differed from confirmed physical feedback: discrepancies report missing requested keys/buttons despite actual input being confirmed; these do not establish a cause of the observed gameplay outcome. Screenshot sampling does not establish an ineffective gameplay interval or a confirmed no-input active-gameplay interval.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 40; registered: 39; rejected: 1.
- `aim_right_fire`: left at (0.80, 0.50) for 150ms; selected by the CPU 1 time(s).
- `aim_up_fire`: left at (0.50, 0.20) for 150ms; selected by the CPU 2 time(s).
- `aim_down_fire`: left at (0.50, 0.80) for 150ms; selected by the CPU 2 time(s).
- `aim_left_fire`: left at (0.20, 0.50) for 150ms; selected by the CPU 2 time(s).
- `move_right_fire`: d+left at (0.80, 0.50) for 200ms; selected by the CPU 11 time(s).
- `move_left_fire`: a+left at (0.20, 0.50) for 200ms; selected by the CPU 3 time(s).
- `move_up_fire`: w+left at (0.50, 0.20) for 200ms; selected by the CPU 3 time(s).
- `move_down_fire`: s+left at (0.50, 0.80) for 200ms; selected by the CPU 3 time(s).
- `aim_center_fire`: left at (0.50, 0.50) for 150ms; selected by the CPU 4 time(s).
- `aim_upright_fire`: left at (0.75, 0.25) for 150ms; selected by the CPU 5 time(s).
- `aim_downright_fire`: left at (0.75, 0.75) for 150ms; selected by the CPU 2 time(s).
- `aim_upleft_fire`: left at (0.25, 0.25) for 150ms; selected by the CPU 2 time(s).
- `aim_downleft_fire`: left at (0.25, 0.75) for 150ms; selected by the CPU 2 time(s).
- `move_right_only`: d for 200ms; selected by the CPU 4 time(s).
- `move_left_only`: a for 200ms; selected by the CPU 3 time(s).
- `move_up_only`: w for 200ms; selected by the CPU 3 time(s).
- `move_down_only`: s for 200ms; selected by the CPU 3 time(s).
- `aim_right_hold`: left at (0.80, 0.50) for 300ms; selected by the CPU 3 time(s).
- `aim_up_hold`: left at (0.50, 0.20) for 300ms; selected by the CPU 4 time(s).
- `aim_down_hold`: left at (0.50, 0.80) for 300ms; selected by the CPU 4 time(s).
- `move_right_aim_upright_fire`: d+left at (0.75, 0.25) for 200ms; selected by the CPU 17 time(s).
- `move_right_aim_center_fire`: d+left at (0.50, 0.50) for 200ms; selected by the CPU 6 time(s).
- `move_right_aim_up_fire`: d+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `move_up_aim_center_fire`: w+left at (0.50, 0.50) for 200ms; selected by the CPU 3 time(s).
- `move_up_aim_right_fire`: w+left at (0.80, 0.50) for 200ms; selected by the CPU 3 time(s).
- `move_up_aim_upright_fire`: w+left at (0.75, 0.25) for 200ms; selected by the CPU 15 time(s).
- `move_down_aim_center_fire`: s+left at (0.50, 0.50) for 200ms; selected by the CPU 10 time(s).
- `move_down_aim_right_fire`: s+left at (0.80, 0.50) for 200ms; selected by the CPU 3 time(s).
- `move_down_aim_upright_fire`: s+left at (0.75, 0.25) for 200ms; selected by the CPU 3 time(s).
- `move_left_aim_center_fire`: a+left at (0.50, 0.50) for 200ms; selected by the CPU 3 time(s).
- `move_left_aim_upright_fire`: a+left at (0.75, 0.25) for 200ms; selected by the CPU 3 time(s).
- `move_left_aim_up_fire`: a+left at (0.50, 0.10) for 200ms; selected by the CPU 3 time(s).
- `move_right_aim_down_fire`: d+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `move_right_aim_downright_fire`: d+left at (0.75, 0.75) for 200ms; selected by the CPU 3 time(s).
- `move_up_aim_down_fire`: w+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `move_up_aim_downright_fire`: w+left at (0.75, 0.75) for 200ms; selected by the CPU 3 time(s).
- `move_down_aim_up_fire`: s+left at (0.50, 0.10) for 200ms; selected by the CPU 0 time(s).
- `move_left_aim_down_fire`: a+left at (0.50, 0.90) for 200ms; selected by the CPU 0 time(s).
- `move_left_aim_downright_fire`: a+left at (0.75, 0.75) for 200ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.5994380459887907s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.80083670001477s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.596550374000799s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.198239124962129s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.998841113992967s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.797024099971168s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.604321805993095s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.59530663001351s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.810545492975507s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.601043411006685s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.430996545997914s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.658755051961634s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.474063980975188s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.939153497980442s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 18.741157825978007s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.558844422979746s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 20.37348219798878s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 21.196767178014852s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.808373546984512s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 22.998448855010793s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 23.601950547017623s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 25.798144412983675s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 26.40437085001031s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 26.996500364970416s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 27.59988204599358s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 30.590364953968674s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 31.190104220004287s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 31.81275928596733s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 32.39435501297703s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 35.87309723300859s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 37.265316493983846s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.463572404987644s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 39.267450783983804s: missing keys ['ArrowDown', 'd'], missing buttons [], wheel mismatch=False.
- At 42.08355577598559s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 42.90643147297669s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 43.69728435296565s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 44.93715270399116s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 45.74156861699885s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.39433460897999s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 47.99392584699672s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 48.79208515398204s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 49.58961519401055s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 51.23886166000739s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 52.45668516197475s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 53.67969479697058s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 54.26815754099516s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 55.26383191696368s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 56.262225579994265s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 56.86742249998497s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 57.46922657598043s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 58.06363737996435s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 58.66385867196368s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 59.263008243986405s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 59.86230951896869s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 60.856002373970114s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 61.45589247700991s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 62.08111088798614s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 62.681788549001794s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 63.30791875900468s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 63.926275983976666s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 64.53210905299056s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 65.15675433800789s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 65.76707708497997s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 66.35165943496395s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 66.94559899100568s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 67.54611155996099s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 68.54716315300902s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 69.35089490900282s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 70.15464431996224s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 71.34299423597986s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.16805609199218s: missing keys ['ArrowLeft', 'w'], missing buttons [], wheel mismatch=False.
- At 72.97208029200556s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 73.79701492196182s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 74.61939165898366s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 76.23899092298234s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 76.83591857901774s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 77.43430924799759s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 78.03378191299271s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 81.42600586399203s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 86.03567933599697s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 86.63652033696417s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 91.42372692801291s: missing keys ['ArrowUp', 's'], missing buttons [], wheel mismatch=False.
- At 95.63331972598098s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 96.23342136800056s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.

## off_line — v2040-20261220_102550-gcastarter_r01_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 2.856544318227356/3.4407519290107302/3.4407519290107302 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=78.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~9.0s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~4.4s across 3 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~87.1s, death_or_restart ~9.0s, start_screen ~3.8s.
- **Trace candidates for visual confirmation:** 13 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 2.856544318227356; p95 3.4407519290107302; max 3.4407519290107302 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 78.

### Detected problems

- **start_screen 0.2–4.0s (3.8s):** The episode begins on the OFF LINE title screen. Space is requested and physically confirmed before gameplay is visible at the next sample.
  - Screenshots: [0.2s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.0s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000080.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): Space was physically held as requested to start the game..
- **death_or_restart 42.0–46.6s (4.6s):** The title/restart screen appears after active gameplay; screenshot shows final score 13 and high score 20. The next sampled screen is active gameplay, consistent with a restart.
  - Screenshots: [42.0s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000840.jpg), [46.6s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000932.jpg); actions: idle ×3, ArrowDown+ArrowLeft, Space.
  - Cause (confirmed): The game returned to its title/restart screen with a recorded final score..
- **death_or_restart 55.8–60.2s (4.4s):** A title/restart screen appears after gameplay and shows final score 12; active gameplay is visible again at the next sample.
  - Screenshots: [55.8s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001116.jpg), [60.2s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001204.jpg); actions: idle, ArrowDown+ArrowLeft, ArrowUp+Space, ArrowRight, ArrowLeft+Space.
  - Cause (confirmed): The title/restart screen with final score 12 is visible after active gameplay..
- **no_input_active_gameplay 23.6–24.6s (1.0s):** No physical inputs are reported during this interval. Gameplay is active at both bounding screenshots; score stays 7, so this may be intentional waiting rather than a demonstrated failure to act.
  - Screenshots: [24.6s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000492.jpg), [20.6s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000412.jpg), [29.4s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000588.jpg); actions: ArrowLeft+Space, ArrowUp ×5, ArrowLeft+ArrowUp ×4, ArrowRight+Space ×2, ArrowDown, Space ×2, idle ×4, ArrowRight ×2, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft.
  - Cause (unknown): not established.
- **no_input_active_gameplay 32.6–33.8s (1.2s):** Gameplay remains active while no physical input is reported; score is 8 at both bounding samples. Could be intentional waiting.
  - Screenshots: [33.2s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000664.jpg), [29.4s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000588.jpg), [37.8s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000756.jpg); actions: ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×4, ArrowLeft ×2, ArrowDown ×2, Space ×4, idle ×4, ArrowDown+Space ×2, ArrowLeft+Space ×2, ArrowUp+Space ×4, ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 52.8–55.0s (2.2s):** No-input interval falls within active play, bounded by active gameplay screenshots. Score remains 1 in the visible samples; this may be intentional waiting. The no-key chunks are reported as having no confirmed physical input.
  - Screenshots: [55.8s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001116.jpg), [50.6s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001012.jpg), [60.2s](../episodes/v2040-20261220_102550-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001204.jpg); actions: ArrowLeft, ArrowLeft+Space ×3, ArrowUp ×3, ArrowDown, Space ×2, idle ×4, ArrowRight+ArrowUp ×2, ArrowRight ×4, ArrowDown+ArrowLeft ×4, ArrowUp+Space ×2, ArrowDown+ArrowRight ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay repeatedly starts, accumulates score, and resets to title/restart screens. There are visible score and player-position changes during the repeated no-key segments, so they are not uniformly no-result. Some short no-input intervals occur during active play, but the evidence cannot distinguish intentional waiting from ineffective input. The trace reports 9/9 strategic responses with no failures; deterministic latency is mean 2.856544318227356 s, p95 3.4407519290107302 s, max 3.4407519290107302 s. Execution metrics report zero validation or execution failures, but numerous requested-versus-observed key discrepancies: actual input was confirmed while requested keys were missing in the listed executions. In the supplied screenshot excerpts, at least one request for ArrowLeft+Space had no observed held keys (1bd371d71b634b5a8586b48010fe5a56); this establishes a discrepancy, not a cause for any specific score reset. No menus or pauses are visible.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2123754839994945s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0125971919624135s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8118746929685585s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.413260294997599s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.212347663997207s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011530645948369s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815351505996659s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.41230997099774s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.213767220964655s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.018015155976173s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.815135945973452s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.615666407975368s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.221699739980977s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.010721704980824s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 16.81180535198655s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 18.81119818595471s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.610201232950203s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 20.41890951897949s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.219802943989635s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.212030187947676s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 24.611113916966133s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.41265710198786s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.210745355987456s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.811571093974635s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 29.610571575001813s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.61342196597252s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 32.21564354095608s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 33.81084915495012s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 35.41364728298504s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.61528366297716s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.21060720895184s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 38.01042832195526s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 38.810650623985566s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 39.61091411794769s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.41719262296101s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 44.010972456948366s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 44.81071290897671s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.209832890948746s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 48.00972939794883s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 48.81108771398431s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.613417301967274s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.41427809995366s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.009405781980604s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 57.81050988199422s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 58.609858676965814s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.40997855796013s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.21343732398236s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 62.21407949598506s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.61115550395334s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.4098891899921s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.20946331199957s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 65.80949661595514s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 66.01447909499984s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.60909579799045s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 68.41048943297938s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 69.00902351998957s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.61264974495862s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 72.41340787999798s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 76.20860806695418s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.00864971295232s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 77.81038719997741s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.61119409598177s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.61376378696878s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 81.41232027899241s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 82.21234986995114s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 84.00920285296161s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.80935628595762s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.80896049697185s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.60868259397103s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.208118437964s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 88.00857847399311s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 88.80767153698253s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 89.61201740399702s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.61179119499866s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 92.41287280595861s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.00967210700037s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.80892419494921s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 98.80761801399058s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
