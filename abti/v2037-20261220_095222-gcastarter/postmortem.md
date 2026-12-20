# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2037-20261220_095222-gcastarter_r01_01_asteroid_capitalist

Duration: 101.38s; visual review: `complete`.

### Trace metrics

Strategic LLM: 6 requests; 5 responses; latency mean/p95/max = 10.068401327810715/18.339991672022734/18.339991672022734 s; failed=1, timeouts=0, invalid=2, unanswered=0.
Scripts/actions: validation failures=2; execution failures=0; confirmed requested/executed discrepancies=78.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~38.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~58.6s, death_or_restart ~38.6s, start_screen ~4.0s.
- **Trace candidates for visual confirmation:** 5 input-free; 2 repeated-action windows.
- **Strategic LLM latency:** mean 10.068401327810715; p95 18.339991672022734; max 18.339991672022734 seconds.
- **Strategic LLM response errors:** failed 1; timeouts 0; invalid 2; unanswered 0.
- **Script execution errors:** validation 2; execution 0; input discrepancies 78.

### Detected problems

- **start_screen 0.2–4.2s (4.0s):** The episode begins on the title/instructions screen and remains there until gameplay is visible at the next sample. A brief left-click input was confirmed, but the screenshot at 0.2 seconds still shows the Play button; the subsequent transition is bounded by the 0.2 and 4.2 second samples.
  - Screenshots: [0.2s](../episodes/v2037-20261220_095222-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [4.2s](../episodes/v2037-20261220_095222-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000084.jpg); actions: left mouse, idle, a + left mouse ×2, s + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 62.8–101.4s (38.6s):** Between the active-gameplay sample at 59.6 seconds and the title screen at 62.8 seconds, gameplay ends and the game displays its congratulations/earnings restart screen. The transition time is approximate and bounded by those samples.
  - Screenshots: [62.8s](../episodes/v2037-20261220_095222-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001256.jpg), [65.8s](../episodes/v2037-20261220_095222-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001316.jpg), [69.2s](../episodes/v2037-20261220_095222-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001384.jpg); actions: a+s, a + left mouse ×2, ArrowLeft+w ×2.
  - Cause (unknown): not established.

### Visual summary

The initial title screen is followed by active gameplay, with score increasing from 0 to 260 and visible player movement. The repeated left-button action candidates overlap periods where score and/or player position changed, so they are not classified as repeated actions with no visible result. Gameplay ends between the 59.6- and 62.8-second samples; the remainder is the post-run title/restart screen. The brief trace-reported no-input interval at 73.2-74.6 seconds is bounded within the active-gameplay portion, but its intent or cause is not established. Deterministic metrics: strategic LLM latency count 5, mean 10.068401327810715 s, p95 18.339991672022734 s, max 18.339991672022734 s; 6 requests, 5 responses, 1 failed, 2 invalid responses. Script metrics report 2 validation failures and 0 execution failures. Requested/executed discrepancies are recorded for 66 executions; each listed discrepancy says actual input was confirmed, although some requested keys/buttons were absent from the observed physical input. No failure cause beyond the reported metric details is established by the supplied screenshots.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.6014785979641601s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.60259770200355s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.402635550010018s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.013632798974868s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.803336401004344s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.6054141279892065s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.405585514963605s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.39764182199724s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.618089322000742s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.412433597957715s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.228031056001782s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.457372695964295s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.284611142007634s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.74620643199887s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 18.545649388979655s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.362585001974367s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 20.176660338009242s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 20.998148259008303s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.617858966987114s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 23.24534305598354s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 24.476959549996536s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 25.312830118986312s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 26.96449208498234s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.77792799496092s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.582673175958917s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 29.370019524008967s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 30.964396046008915s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 31.763555590994656s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 32.56798395398073s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.385167324973736s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 34.61127174698049s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 35.41439162596362s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 36.64371673198184s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.465268780011684s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 38.68202854599804s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.
- At 39.498033463954926s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 40.31359185295878s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 41.96806788496906s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 43.1994538109866s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 43.99789570301073s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.
- At 44.79466597700957s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 46.03299557900755s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.84781790396664s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 48.4806945269811s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 49.64675414399244s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.84694231400499s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 51.64671162900049s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.462188390956726s: missing keys ['ArrowUp', 'd'], missing buttons [], wheel mismatch=False.
- At 53.283747590961866s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 54.10224743100116s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 54.903648898005486s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 56.15331826300826s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 56.95885391696356s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 57.763679024006706s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.554958202003036s: missing keys ['ArrowUp', 's'], missing buttons [], wheel mismatch=False.
- At 59.790283105976414s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 60.60924068198074s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 61.42771341797197s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 62.241936721955426s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 63.081289055000525s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 63.88269934197888s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 65.115005981992s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 65.93329295300646s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 66.53127118595876s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 67.32999709498836s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 68.54460361099336s: missing keys ['ArrowDown', 'd'], missing buttons [], wheel mismatch=False.
- At 69.314021305996s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 70.11309675796656s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 71.31375490495702s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.53293117898284s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 73.75214808195597s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 75.58198144700145s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 76.34384317998774s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 76.94439806300215s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 77.74582403799286s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 86.144103574974s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 86.74662282696227s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 91.7460274460027s: missing keys ['ArrowLeft', 'w'], missing buttons [], wheel mismatch=False.

## off_line — v2037-20261220_095222-gcastarter_r01_02_off_line

Duration: 100.11s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 3.0040094351362705/3.463389449985698/3.463389449985698 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=76.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~6.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~2.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~27.7s across 7 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~90.3s, death_or_restart ~2.8s, start_screen ~6.8s.
- **Trace candidates for visual confirmation:** 9 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 3.0040094351362705; p95 3.463389449985698; max 3.463389449985698 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 76.

### Detected problems

- **start_screen 0.2–7.0s (6.8s):** The initial title screen remained visible across samples despite confirmed Space input at the start. Subsequent execution includes an actual Space press, but the title is still shown at 3.4 s; the game only appears active by 7.0 s.
  - Screenshots: [0.2s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [3.4s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000068.jpg), [7.0s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000140.jpg); actions: idle, ArrowDown+ArrowLeft ×2, ArrowRight, ArrowDown+Space.
  - Cause (unknown): not established.
- **death_or_restart 13.8–16.6s (2.8s):** A title/restart screen appears after active gameplay, showing score/highscore 20; by the next sample gameplay has resumed.
  - Screenshots: [13.8s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000276.jpg), [16.6s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000332.jpg); actions: ArrowLeft, ArrowRight, Space, idle ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 23.4–24.6s (1.2s):** No confirmed physical input in this interval; screenshots bracket active gameplay and show player/score state changing. This may be intentional waiting rather than a control failure.
  - Screenshots: [23.6s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000472.jpg), [27.2s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000544.jpg), [20.2s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000404.jpg); actions: ArrowUp+Space ×2, idle ×3, ArrowLeft+Space ×2, ArrowUp ×4, ArrowLeft+ArrowUp ×4, ArrowRight+Space ×2, Space ×2, ArrowRight ×2, ArrowRight+ArrowUp ×4, ArrowDown+Space ×2, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **no_input_active_gameplay 33.2–34.8s (1.6s):** No confirmed physical input during active play; surrounding screenshots show gameplay, and the score rises from 1 to 7. This appears compatible with intentional waiting while the game advances.
  - Screenshots: [34.2s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000684.jpg), [30.6s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000612.jpg), [37.8s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000756.jpg); actions: ArrowRight+ArrowUp, ArrowDown+Space ×2, ArrowDown+ArrowLeft ×4, ArrowLeft ×2, Space ×5, ArrowLeft+Space ×2, idle ×5, ArrowUp+Space ×2, ArrowRight ×2, ArrowDown ×2, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 43.4–44.8s (1.4s):** No confirmed physical input during bracketed active gameplay. The score remains 5 across samples, but this may be intentional waiting.
  - Screenshots: [44.8s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000896.jpg), [41.4s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000828.jpg), [48.6s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000972.jpg); actions: ArrowRight+Space ×2, Space ×3, idle ×4, ArrowRight ×2, ArrowDown+ArrowRight ×2, ArrowLeft+Space ×2, ArrowDown+Space ×4, ArrowLeft ×4, ArrowLeft+ArrowUp ×2, ArrowUp ×2, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 53.8–55.2s (1.4s):** No confirmed physical input during active gameplay; the player and score change between adjacent samples, suggesting the game continued while waiting.
  - Screenshots: [55.8s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001116.jpg), [52.0s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001040.jpg), [59.2s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001184.jpg); actions: Space ×3, idle ×4, ArrowRight+ArrowUp, ArrowDown+Space ×2, ArrowLeft+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowLeft+ArrowUp ×2, ArrowLeft ×4, ArrowRight ×2, ArrowDown+ArrowRight ×2, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 63.2–64.2s (1.0s):** No confirmed physical input during active play; adjacent gameplay samples show continued score/player-state changes. May be intentional waiting.
  - Screenshots: [62.6s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001252.jpg), [66.0s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001320.jpg), [59.2s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001184.jpg); actions: ArrowRight, ArrowDown+ArrowRight ×2, ArrowRight+Space ×4, ArrowRight+ArrowUp ×6, Space ×4, idle ×3, ArrowUp ×2, ArrowDown ×4, ArrowLeft ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 73.0–74.0s (1.0s):** No confirmed physical input during active gameplay; score and player position change across the bracketed samples, consistent with the game continuing during a wait.
  - Screenshots: [72.8s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001456.jpg), [76.4s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001528.jpg), [69.6s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001392.jpg); actions: ArrowRight+Space, Space ×4, ArrowUp ×2, ArrowDown+Space ×4, ArrowDown ×2, idle ×3, ArrowLeft+Space ×4, ArrowRight ×2, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 80.0–100.1s (20.1s):** No confirmed input after the last sampled gameplay screenshot. Because there is no screenshot for the interval endpoint, the game state and whether waiting was intentional cannot be determined from the supplied visual evidence.
  - Screenshots: [79.8s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001596.jpg), [76.4s](../episodes/v2037-20261220_095222-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001528.jpg); actions: ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft ×2, Space, idle, ArrowLeft+Space ×2, ArrowUp+Space ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay was repeatedly active and scores/player positions changed, with an initial title screen and a post-game restart/title screen. Repeated empty-input calls did not establish lack of visible effect because the game continued to change. Confirmed physical input was often associated with requested keys missing from observed held-key feedback, but the supplied visible examples alone do not establish that this caused a specific gameplay failure. Strategic model latency was 7 requests/responses, mean 3.004 s, p95/max 3.463 s; no model failures. Execution metrics report zero validation or execution failures; the reported discrepancies have confirmed physical input, but many requested keys were absent from the physical feedback.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2118633959908038s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.012748859997373s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8118036900414154s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412639445043169s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.210946206992958s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011308793036733s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.8145384000381455s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.410758930025622s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.212789077020716s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.016978904022835s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.813733057002537s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.614693170995452s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.21830183599377s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.21017604303779s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 18.01145450101467s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 20.01135967002483s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.81498497200664s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.61868738301564s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.417721859994344s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.609324051009025s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 25.411216624022927s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.20963566104183s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.009887141990475s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.21347944199806s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 28.21010628703516s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.0107005549944s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 29.812946135993116s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 30.611723032023292s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.413137094001286s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 32.412892225023825s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 34.8093008720316s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.61144085798878s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 37.21072852099314s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 38.0103981459979s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 38.81111099902773s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 40.415143021033145s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.21438503602985s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.01248305098852s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.81134578003548s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 43.01302231103182s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 44.809976397024s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.61048902902985s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 46.40914976899512s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 47.20925316703506s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.008680767030455s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.41649775701808s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.21378932200605s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 52.01234737504274s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 52.809980491001625s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.41371170303319s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 55.20932390901726s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.00942670699442s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 56.809037884988356s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 59.20849149802234s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.009194765996654s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 60.81204237503698s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.61576871102443s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.81478671199875s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 62.80939661001321s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.20887721603503s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.00853725202614s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 65.80831799999578s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 66.60803730704356s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 68.20854215801228s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 69.00834460300393s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 69.80968672799645s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.61300332500832s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 70.8158296860056s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 71.81150260003051s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 72.6141285020276s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 74.00845266401302s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 74.8086510800058s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 75.60899014602182s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.40821513801347s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 78.81037735403515s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 79.60802745999536s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
