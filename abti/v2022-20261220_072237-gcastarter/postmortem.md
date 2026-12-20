# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist

Duration: 101.35s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 4 responses; latency mean/p95/max = 15.09969949076185/16.276104412972927/16.276104412972927 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=49.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~26.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~15.5s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~58.6s, death_or_restart ~15.5s, start_screen ~26.6s.
- **Trace candidates for visual confirmation:** 4 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 15.09969949076185; p95 16.276104412972927; max 16.276104412972927 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 49.

### Detected problems

- **start_screen 0.6–27.2s (26.6s):** The title/instructions screen remained visible across samples while inputs were issued; the trace shows repeated ArrowUp/ArrowLeft and left-click actions, but these did not start gameplay until a later input sequence. Ambient asteroid motion is not progress. The supplied views do not establish why the Play control was not activated.
  - Screenshots: [0.6s](../episodes/v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg), [3.8s](../episodes/v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000076.jpg), [6.6s](../episodes/v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000132.jpg); actions: ArrowUp, ArrowLeft, left mouse, d, w + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 85.8–101.3s (15.5s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [85.8s](../episodes/v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001716.jpg), [89.4s](../episodes/v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001788.jpg), [94.2s](../episodes/v2022-20261220_072237-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001884.jpg); actions: left mouse ×3, d + left mouse, s + left mouse.
  - Cause (unknown): not established.

### Visual summary

Gameplay began between 23.6 s and 27.2 s and earned $520 before transitioning to a completion screen by 85.8 s. Early inputs left the title screen unchanged for about 26.6 s. Score progressed during active play, so repeated inputs in scoring intervals are not classified as ineffective; no-input time after completion is not active-gameplay inactivity. Deterministic metrics report 5 strategic requests, 4 responses, 1 unanswered request, mean latency 15.09969949076185 s, p95/max 16.276104412972927 s, and 188 confirmed physical-input observations. Multiple requested signatures omitted requested keys/buttons despite confirmed physical input; these discrepancies do not independently establish the game-level cause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `sustained-evasive-fire`: w+d+left at (0.80, 0.50) for 1200ms; selected by the CPU 2 time(s).
- `retreat-and-fire-at-right-flank`: a+left at (0.83, 0.35) for 1000ms; selected by the CPU 2 time(s).
- `sweep-up-fire-center-right`: w+left at (0.70, 0.50) for 1200ms; selected by the CPU 2 time(s).
- `dive-away-while-firing-up-right`: s+left at (0.75, 0.25) for 900ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 0.8166422069771215s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.2175610199919902s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.6144963839906268s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.0340126900118776s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.4529951729928143s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.110774611996021s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.5036498340195976s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 3.905775872990489s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.317830159969162s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.733019832987338s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.154744454019237s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 5.553539098997135s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.951743105018977s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.366358809988014s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.782824017980602s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 7.206512364966329s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 7.602880985010415s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 8.005355158005841s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 8.401529603987s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 8.815318125998601s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 9.234203086001799s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 9.633952202973887s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 10.032202565984335s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 10.451241946022492s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 13.074660128972027s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 13.474491650005803s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 13.875018767022993s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 14.293545485008508s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 14.711895711021498s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 15.12531604198739s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.530867841967847s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 15.930653267016169s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 16.348687429970596s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 16.763752989994828s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.179477757017594s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.578338837018237s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 17.974063718982507s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 18.392096890020184s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 18.80652448197361s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.228106354014017s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 19.62371615099255s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 20.03047895396594s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 20.44849261798663s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 20.860623418993782s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 21.275363066990394s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.67887676099781s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 22.0767640019767s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 22.494840283994563s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 25.165252357022837s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_072237-gcastarter_r01_02_off_line

Duration: 100.07s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 4.985960351375979/10.444688825984485/10.444688825984485 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=100.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~90.5s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~4.2s, death_or_restart ~90.5s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 38 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 4.985960351375979; p95 10.444688825984485; max 10.444688825984485 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 100.

### Detected problems

- **start_screen 0.6–5.4s (4.8s):** Initial title screen remained visible until gameplay began; Space was physically confirmed at 0.39s, while the next screenshot still shows the prompt. Timing is bounded by the 0.6s and 5.4s samples.
  - Screenshots: [0.6s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [5.4s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000108.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, ArrowLeft, Space.
  - Cause (unknown): not established.
- **death_or_restart 5.4–20.0s (14.6s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [5.4s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000108.jpg), [10.2s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000204.jpg), [15.6s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000312.jpg); actions: ArrowUp ×2, ArrowDown+ArrowLeft, ArrowRight+ArrowUp, Space.
  - Cause (unknown): not established.
- **death_or_restart 24.2–100.1s (75.9s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [24.2s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000484.jpg), [27.8s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000556.jpg), [31.4s](../episodes/v2022-20261220_072237-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000628.jpg); actions: idle, ArrowDown, ArrowUp ×2, ArrowRight.
  - Cause (unknown): not established.

### Visual summary

The initial run shows score-changing activity on title/restart screens, followed by one clearly active playfield sample at 20.0s. By 24.2s the game is back at the title/restart screen and remains there through episode end. Later repeated movement and no-key commands produce no visible gameplay state change. The trace reports mean strategic latency 4.985960351375979s, p95 10.444688825984485s, max 10.444688825984485s; 8/8 responses succeeded. It also reports 129 confirmed physical-input observations and many requested-versus-confirmed key discrepancies; the first shown Space action was physically confirmed, while many later discrepancy records lack requested keys despite actual input confirmation. No cause for the return to restart screen or subsequent persistence is directly established.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: cited screenshots do not overlap the problem interval
- death_or_restart: execution c40fb8a441fa4d1090f52acf5c9690d4 falls outside the problem interval

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 4.422758288972545s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.822310275980271s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.224410826980602s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.822984998987522s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.222534829983488s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.62269661098253s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.02256698498968s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.623167904966976s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 22.821263339952566s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.223275805998128s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.621515799954068s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 24.822949944995344s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 25.221097695990466s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.62067804596154s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.82185666199075s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.222209621977527s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.62043246399844s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.821797359967604s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 29.220813319960143s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.62273024697788s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.824993718997575s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.222031996992882s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.62135741795646s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 35.22145702497801s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.62471084098797s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 36.82212552195415s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 37.221325737948064s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.62038153299363s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 38.82267371896887s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 39.22057353396667s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 39.62125411996385s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.820903795945924s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 41.2207098089857s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 41.62175149196992s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.82087372796377s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 43.220110732945614s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.61958986398531s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 47.21997971495148s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.62066405796213s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 48.82034094497794s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 49.219811698945705s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.62458028795663s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.82656394597143s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 51.22094891296001s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.62015909794718s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.82673094799975s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 53.21969512797659s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.62066292198142s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.82068905496271s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 55.21910463797394s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.62029354798142s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.220829513971694s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.61693243595073s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.82638014497934s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 61.22438557795249s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.624566234997474s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 62.82404348696582s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 63.225469181954395s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.62351825699443s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.8248971789726s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 65.22545343096135s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.62637865595752s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 66.82441479194677s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 67.2251088929479s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.62387886195211s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.22685541998362s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.6246250399854s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 72.82601735799108s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 73.22510461194906s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.62455293396488s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 74.82367700297618s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 75.22502672497649s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.62498979299562s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.81708212097874s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 77.21566249395255s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.61551394296112s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.8160449930001s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 79.21726679499261s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 79.61500341398641s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 83.21683876996394s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 83.61508669896284s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 84.81581912696129s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 85.21572594996542s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.61646989395376s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.81563322700094s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 87.21557861199835s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.61481078894576s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 88.81507558899466s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.21617504098685s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 89.61473348294385s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 90.8159103349899s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 91.21588964399416s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.61522647697711s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.21703968098154s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.61476176197175s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.8164832170005s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 97.21586238994496s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.61540435795905s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 98.81667621899396s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 99.21654773596674s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
