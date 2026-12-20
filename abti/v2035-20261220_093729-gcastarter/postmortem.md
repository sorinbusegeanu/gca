# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist

Duration: 100.87s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 4.471343662007712/5.348759689019062/5.348759689019062 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=86.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~14.1s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~81.6s, death_or_restart ~14.1s, start_screen ~5.0s.
- **Trace candidates for visual confirmation:** 6 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 4.471343662007712; p95 5.348759689019062; max 5.348759689019062 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 86.

### Detected problems

- **start_screen 0.2–5.2s (5.0s):** Initial title/instructions screen with Play button before gameplay. A left-click input is confirmed, but this sample still shows the title screen.
  - Screenshots: [0.2s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.2s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000104.jpg); actions: left mouse ×2, idle, a + left mouse, s + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 86.8–100.9s (14.1s):** The completed-game title/restart screen appears by the 86.8 screenshot after active gameplay, showing congratulations and $390; it remains through the final sample. Later inputs do not visibly leave this screen. Adjacent sample times bound the transition.
  - Screenshots: [86.8s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001736.jpg), [89.8s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001796.jpg), [95.8s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001916.jpg); actions: s + left mouse, left mouse ×4.
  - Cause (unknown): not established.
- **no_input_active_gameplay 78.2–80.8s (2.6s):** Trace reports no input during this interval, but the game is active and the score remains 390 across adjacent score samples. This may be intentional waiting; the screenshots do not establish why input stopped.
  - Screenshots: [76.8s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001536.jpg), [73.2s](../episodes/v2035-20261220_093729-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001464.jpg); actions: d + left mouse, left mouse ×6, w + left mouse ×2, s + left mouse ×4, w ×2, a ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay started after the initial title screen and earned $390 before transitioning to the completed-game title/restart screen. Score and player position changed repeatedly, so the listed click sequences cannot generally be labeled as having no visible result. Deterministic strategic latency: 9 requests/responses, mean 4.471343662007712 s, p95/max 5.348759689019062 s; no strategic failures or timeouts. Execution failures and validation failures: 0. Requested-versus-executed discrepancies are numerous, including omitted requested keys/buttons; the supplied discrepancy records confirm physical input but do not establish the cause of missed score gains. No-input intervals are not inferred as failures where gameplay status is unestablished.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `sustain-fire-right`: left at (0.80, 0.50) for 1000ms; selected by the CPU 22 time(s).
- `sustain-fire-left`: left at (0.20, 0.50) for 1000ms; selected by the CPU 22 time(s).

### Requested versus executed inputs

- At 1.6161188409896567s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.81798841903219s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.618454340030439s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.2202568569919094s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.027058981009759s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.820085382030811s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.624634300009347s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.621796866005752s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.825728108000476s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.629734059039038s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.452829929010477s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.667459529999178s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.255873385991435s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 15.859296101029031s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 16.65391096501844s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.451484061020892s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 18.6605919910362s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 20.250999367039185s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 23.12464881304186s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 24.356711479020305s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 25.354206474032253s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 25.957617889042012s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 26.752709202002734s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 27.556089444027748s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.357395609025843s: missing keys ['ArrowUp', 's'], missing buttons [], wheel mismatch=False.
- At 29.157184200012125s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 29.75466083700303s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 30.94648035801947s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 31.768402878020424s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.407226648996584s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 34.226970449031796s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.00921838101931s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.60885846603196s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 36.213076613028534s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 36.807051872019656s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 37.608719095005654s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.40545373101486s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 39.60703509498853s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 40.794585833034944s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 42.03420591301983s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 43.26525487401523s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.07370305899531s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 44.885928118019365s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 45.469552888011094s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 46.073323957039975s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.06975024903659s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 48.26805226004217s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 49.07263947202591s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 50.663740223040804s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.46457602904411s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.11848345200997s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 53.937129778030794s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 54.74273097299738s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 55.31773092702497s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 55.91909909504466s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 56.517692673020065s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 57.32003794104094s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 58.120224023004994s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.
- At 58.92232461302774s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 60.51237592403777s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.71553103602491s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 62.54542202502489s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 63.34227932902286s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 64.95405781199224s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 65.53611051203916s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 66.14091948902933s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 66.73287085199263s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 67.33401335199596s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 68.13372168201022s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 68.9364943120163s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 69.74136683699908s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 71.32952719304012s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 72.58506528602447s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 73.38919636700302s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 74.62184859201079s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 75.39894147403538s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 76.00200889701955s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 76.60362664802233s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 77.8268864720012s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 81.6005366340396s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 86.40784199599875s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 87.0089491790277s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 89.20499411103083s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 91.81032932200469s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 96.80370872298954s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 99.00439857802121s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2035-20261220_093729-gcastarter_r01_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 2.578555879118438/2.648551484977361/2.648551484977361 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=98.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~12.2s across 10 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~96.1s, start_screen ~3.8s.
- **Trace candidates for visual confirmation:** 10 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 2.578555879118438; p95 2.648551484977361; max 2.648551484977361 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 98.

### Detected problems

- **start_screen 0.2–4.0s (3.8s):** The episode opens on the OFF LINE title/start screen. Space was physically confirmed at 0.013 s, and gameplay is visible by the next sample at 4.0 s; the exact transition time is not sampled.
  - Screenshots: [0.2s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000080.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.2–5.4s (1.2s):** Trace reports no physical input during this interval. Samples bracketing the interval show active gameplay; this may be intentional waiting, and no evidence establishes why input was absent.
  - Screenshots: [4.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000080.jpg), [8.6s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000172.jpg), [0.2s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 15.2–16.6s (1.4s):** Trace reports no physical input during this interval, while bracketing samples show gameplay. The score changes from 20 to 8 across the surrounding samples, so this is not evidence of a frozen scene; intentional waiting cannot be ruled out.
  - Screenshots: [17.2s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000344.jpg), [13.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000260.jpg), [21.4s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000428.jpg); actions: ArrowLeft+ArrowUp, ArrowLeft ×5, ArrowDown+ArrowRight ×4, ArrowLeft+Space ×4, idle ×4, ArrowUp ×3, ArrowDown, ArrowRight, Space ×2, ArrowDown+Space ×2, ArrowUp+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 22.6–23.6s (1.0s):** Trace reports no physical input during active gameplay samples. No evidence distinguishes intentional waiting from an omission.
  - Screenshots: [21.4s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000428.jpg), [25.4s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000508.jpg); actions: ArrowLeft ×2, ArrowUp+Space ×4, ArrowLeft+Space ×2, Space ×3, idle ×4, ArrowUp ×2, ArrowRight+Space ×2, ArrowLeft+ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown+ArrowRight ×2, ArrowRight+ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 33.4–34.6s (1.2s):** Trace reports no physical input during this interval; the surrounding samples show active gameplay. Intentional waiting remains possible.
  - Screenshots: [33.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000676.jpg), [29.6s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000592.jpg), [38.4s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000768.jpg); actions: ArrowRight+ArrowUp, ArrowDown+ArrowLeft ×2, ArrowDown+Space ×2, ArrowLeft+Space ×4, Space ×4, ArrowRight+Space ×2, idle ×4, ArrowLeft+ArrowUp ×2, ArrowUp+Space ×2, ArrowDown ×2, ArrowLeft ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 42.4–43.6s (1.2s):** Trace reports no physical input during active gameplay; the bracketing samples show score and player-state changes. The gap may be intentional.
  - Screenshots: [42.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000856.jpg), [38.4s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000768.jpg), [47.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000956.jpg); actions: ArrowLeft, ArrowLeft+Space ×4, Space ×5, ArrowDown+ArrowRight ×4, ArrowDown+Space ×2, idle ×2, ArrowDown+ArrowLeft ×2, ArrowDown ×2, ArrowRight ×2, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 53.0–54.0s (1.0s):** Trace reports no physical input during active gameplay. Bracketing samples show ongoing gameplay and score increase; intent is unknown.
  - Screenshots: [52.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001040.jpg), [56.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001136.jpg), [47.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000956.jpg); actions: Space ×2, idle ×4, ArrowUp+Space ×2, ArrowLeft+ArrowUp ×2, ArrowDown+Space ×3, ArrowLeft+Space ×4, ArrowDown+ArrowRight ×2, ArrowUp ×2, ArrowRight+Space ×4, ArrowLeft ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 62.6–63.8s (1.2s):** Trace reports no physical input during active gameplay. The surrounding samples show active play; whether the gap was intentional is not established.
  - Screenshots: [61.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001220.jpg), [65.4s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001308.jpg); actions: ArrowLeft+Space ×2, ArrowDown+Space ×2, ArrowDown+ArrowRight ×2, Space ×5, idle ×4, ArrowLeft ×2, ArrowRight+Space ×2, ArrowRight ×2, ArrowLeft+ArrowUp ×2, ArrowRight+ArrowUp ×5.
  - Cause (unknown): not established.
- **no_input_active_gameplay 72.6–73.6s (1.0s):** Trace reports no physical input during active gameplay; bracketing samples show score and player-position changes. This may be intentional waiting.
  - Screenshots: [73.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001476.jpg), [69.6s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001392.jpg), [78.2s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001564.jpg); actions: ArrowRight+ArrowUp ×10, ArrowDown+ArrowLeft ×4, idle ×4, Space ×2, ArrowDown+ArrowRight ×2, ArrowDown ×2, ArrowUp+Space ×2, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 83.0–84.6s (1.6s):** Trace reports no physical input during active gameplay. Samples on either side show active gameplay; no evidence identifies the reason for the gap.
  - Screenshots: [82.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001640.jpg), [86.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001736.jpg), [78.2s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001564.jpg); actions: ArrowRight+Space ×4, ArrowDown+Space ×6, Space ×5, ArrowRight+ArrowUp ×2, ArrowLeft+Space ×2, idle ×4, ArrowDown+ArrowRight ×2, ArrowLeft+ArrowUp ×2, ArrowLeft ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 93.4–94.8s (1.4s):** Trace reports no physical input during active gameplay. The surrounding samples show gameplay and later score change; intentional waiting cannot be excluded.
  - Screenshots: [95.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001916.jpg), [91.0s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001820.jpg), [99.8s](../episodes/v2035-20261220_093729-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001996.jpg); actions: idle ×3, ArrowLeft ×2, ArrowRight+ArrowUp ×2, ArrowLeft+Space ×6, Space ×2, ArrowDown+ArrowRight ×6, ArrowRight ×4, ArrowDown+Space ×2, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

The title screen is followed by continuous visible gameplay, with repeated score changes and player-position changes; no menu, death/restart screen, or screenshot-confirmed repeated-action/no-result period is evident. Same-signature input-free chunks early (0.41–15.21 s) and at 48.61–63.81 s cannot be called ineffective actions: gameplay scores change in the surrounding samples, and these chunks confirm no physical inputs. The repeated ArrowRight+ArrowUp window around 66.61–71.41 s also shows score/player changes, so it is not classified as no-result. Deterministic metrics: strategic LLM 9/9 responses, zero failures/timeouts/invalid responses, mean latency 2.578555879118438 s, p95 2.648551484977361 s, max 2.648551484977361 s. Script validation/execution failures are zero. Many requested keys are absent in the discrepancy list, but every listed discrepancy has actual_input_confirmed=true; supplied samples do not directly establish those requested-versus-observed differences as a gameplay cause.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2118525780388154s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.012393831042573s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.811892878031358s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.4114628480165266s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.211356252024416s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.010313499020413s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.814059203024954s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.409909292007796s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.212155434011947s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.01232155499747s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.812935429043137s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.611244021041784s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.214134063047823s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.609342732990626s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.40985996800009s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 18.209443899046164s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 19.010205678991042s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.811210278014187s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.413765050994698s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.21339121204801s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 23.609785809007008s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.812064163037576s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.809465971018653s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 25.40997957199579s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 26.209504925995134s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 27.009697953995783s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.609948298020754s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.4092188810464s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 30.21074123500148s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 31.013425138022285s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 31.811983029998373s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 34.610401182028s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.60960539703956s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 37.4092631280073s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 38.208916516043246s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 39.0086981470231s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 40.00917868904071s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.21360205102246s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 41.21255500102416s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.01282839803025s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 43.60843407199718s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 44.409372577036265s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 45.21239952603355s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 47.00866834301269s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 47.80915718403412s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 49.409065404033754s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 50.209749883040786s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.011480534041766s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.812075563997496s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 52.60916931001702s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.00971696001943s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.00862779899035s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.808555338997394s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 56.6083758220193s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 58.20784793404164s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 59.009440758032724s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 59.80999844800681s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 61.41130656999303s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 62.21131699701073s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 64.6087738390197s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 65.40859929600265s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 66.20798686699709s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.0083471830003s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.21078386902809s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 68.20794657501392s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.0079325090046s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.81126727804076s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.61326006799936s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.41182700701756s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.21087923902087s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 74.40857698599575s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 75.20744903601008s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.00802743301028s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 77.60773715004325s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 78.40927494701464s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 79.0082865000004s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 79.80869067902677s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 80.01116376899881s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 81.0102537930361s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 81.81034363299841s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 82.60792559100082s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 85.40612060402054s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 86.00783096399391s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.80658648000099s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.60773108300054s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 89.20773603499401s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 90.00722371699521s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.8119040770107s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 91.61053104401799s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 92.4076782540069s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 93.01187862199731s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 94.80741587100783s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.60752920102095s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.40593645902118s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.20585732604377s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.4102440100396s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 98.40617597202072s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 99.20694912399631s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
