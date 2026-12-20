# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2033-20261220_091138-gcastarter_r01_01_asteroid_capitalist

Duration: 101.37s; visual review: `complete`.

### Trace metrics

Strategic LLM: 4 requests; 2 responses; latency mean/p95/max = 20.845551383012207/29.480243714002427/29.480243714002427 s; failed=2, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=57.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~36.0s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~60.8s, death_or_restart ~36.0s, start_screen ~4.4s.
- **Trace candidates for visual confirmation:** 4 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 20.845551383012207; p95 29.480243714002427; max 29.480243714002427 seconds.
- **Strategic LLM response errors:** failed 2; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 57.

### Detected problems

- **start_screen 0.2–4.6s (4.4s):** Initial title/Play screen before active gameplay; gameplay begins by the next sample. An early mouse click is confirmed, but transition timing is only bounded by samples.
  - Screenshots: [0.2s](../episodes/v2033-20261220_091138-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [4.6s](../episodes/v2033-20261220_091138-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000092.jpg); actions: left mouse, idle, a + left mouse, s + left mouse ×2.
  - Cause (unknown): not established.
- **death_or_restart 65.4–101.4s (36.0s):** The game transitions from active play to a completed-game title screen showing $410 earned, bounded by active gameplay at 75.2 and the title screen at 94.0. Exact transition time is not sampled.
  - Screenshots: [65.4s](../episodes/v2033-20261220_091138-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001308.jpg), [69.8s](../episodes/v2033-20261220_091138-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001396.jpg), [75.2s](../episodes/v2033-20261220_091138-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001504.jpg); actions: d + left mouse ×2, left mouse ×3.
  - Cause (unknown): not established.

### Visual summary

Gameplay progressed from the initial title screen to $410, then ended on the completed-game title screen. Scores increased during most sampled active-play periods; the notable stall is the 76.6–92.6 s input-free active-game interval with score fixed at 410, though waiting intent is unknown. Deterministic metrics report 4 strategic requests, 2 responses, 2 failures, mean latency 20.845551383012207 s and p95 29.480243714002427 s; 0 script validation or execution failures. Reported requested/executed discrepancies confirm physical input but omit requested keys/buttons as listed in the trace; they do not establish a gameplay cause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `aim_right_upper_sustained_fire`: left at (0.85, 0.25) for 3000ms; selected by the CPU 38 time(s).
- `aim_center_sustained_fire`: left at (0.65, 0.60) for 3000ms; selected by the CPU 63 time(s).
- `advance_right_fire_upper`: ArrowRight+d+left at (0.80, 0.35) for 2500ms; selected by the CPU 26 time(s).
- `sustained_fire_center_long`: left at (0.50, 0.50) for 4000ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.6262822750140913s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.6269189110025764s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.429277823015582s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.04002728802152s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.829738088010345s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.625889340008143s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.432784400007222s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.024460730026476s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.222150888002943s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.045568567991722s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 12.855013008986134s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.045172922022175s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 14.839317862002645s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.306751839001663s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 18.10552042303607s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 18.925743200001307s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.738223396008834s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 20.548666018992662s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.172085925005376s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 22.813731722009834s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 24.035050917998888s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 24.859206342021935s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 26.54154795402428s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.362650708004367s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.16864406201057s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.97457778203534s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 30.202462174987886s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 30.99799218599219s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 31.806011294014752s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 32.626609841012396s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 33.859832362039015s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 34.66080209502252s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 35.89146208000602s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.70486920198891s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 37.915276776009705s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.
- At 38.73937385203317s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 39.524785132030956s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 40.13524079503259s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 40.722538892005105s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 59.403484323003795s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 60.62082167103654s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 61.42164650699124s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.24059447302716s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 63.12469222903019s: missing keys ['ArrowUp', 'd'], missing buttons [], wheel mismatch=False.
- At 63.936514498025645s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 65.17663760000141s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 65.9850241880049s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 67.22186980699189s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 68.01684711902635s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 69.25095338904066s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 70.06711904000258s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 71.2398606929928s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.03779639903223s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 73.25501453899778s: missing keys ['ArrowUp', 's'], missing buttons [], wheel mismatch=False.
- At 75.45814368402353s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 76.2661288229865s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 77.0696273620124s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.

## off_line — v2033-20261220_091138-gcastarter_r01_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 13.466310217406136/21.597441636957228/21.597441636957228 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=97.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~12.0s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~4.2s across 3 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~83.7s, death_or_restart ~12.0s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 3 input-free; 0 repeated-action windows.
- **Strategic LLM latency:** mean 13.466310217406136; p95 21.597441636957228; max 21.597441636957228 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 97.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Episode begins at the OFF LINE title/instructions screen. A confirmed Space press was supplied to start; subsequent sample shows active play.
  - Screenshots: [0.2s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): not established.
- **death_or_restart 39.2–43.4s (4.2s):** Active gameplay is followed by the title/restart screen with score 12 and high score 20. This is a lifecycle transition, not a menu interval to count as gameplay.
  - Screenshots: [39.2s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000784.jpg), [43.4s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000868.jpg); actions: idle, ArrowDown+ArrowLeft, ArrowRight+ArrowUp, ArrowLeft, ArrowLeft+Space.
  - Cause (unknown): not established.
- **death_or_restart 69.6–77.4s (7.8s):** Active gameplay transitions to the title/restart screen showing score 7 and high score 37. It remains on that screen at the next sample; no restart-triggering action is established.
  - Screenshots: [69.6s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001392.jpg), [74.0s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001480.jpg), [77.4s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001548.jpg); actions: idle, ArrowDown ×3, ArrowRight.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.4–5.4s (1.0s):** Trace flags an input-free interval requiring visual review. The adjacent samples show ongoing active play and score change from 5 to 2 across the interval; this was not a static pause, and its intentionality is unclear.
  - Screenshots: [4.4s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg), [8.6s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000172.jpg), [0.2s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 26.0–27.6s (1.6s):** Trace flags an input-free interval during active gameplay. Score is 12 at both adjacent samples and the player visibly changes position; this could reflect intentional waiting or ongoing game motion, and no cause is established.
  - Screenshots: [26.2s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000524.jpg), [30.4s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000608.jpg), [21.6s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000432.jpg); actions: ArrowLeft+ArrowUp ×2, ArrowRight ×4, ArrowLeft+Space ×2, Space ×5, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, idle ×3, ArrowUp+Space ×2, ArrowUp ×2, ArrowLeft ×4.
  - Cause (unknown): not established.
- **no_input_active_gameplay 64.6–66.2s (1.6s):** Trace flags an input-free interval during active gameplay. The adjacent samples show a score decrease from 37 to 4 and a changed player position; the interval was not static, but it may have been intentional waiting. No cause is directly established.
  - Screenshots: [65.2s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001304.jpg), [69.6s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001392.jpg), [60.4s](../episodes/v2033-20261220_091138-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001208.jpg); actions: ArrowDown+ArrowLeft, ArrowLeft+ArrowUp ×6, ArrowUp+Space ×2, ArrowRight+Space ×2, Space ×2, idle ×4, ArrowLeft ×2, ArrowDown+ArrowRight ×2, ArrowDown ×4, ArrowLeft+Space ×2, ArrowRight ×2.
  - Cause (unknown): not established.

### Visual summary

Three runs are visible, separated by title/restart screens. Scores and player positions change frequently, so repeated action sequences are not classified as having no result. Deterministic metrics report 5/5 strategic responses with no failures and mean latency 13.466310217406136 s, p95 21.597441636957228 s, max 21.597441636957228 s. Script execution had zero validation or execution failures. The trace records many requested-versus-observed key discrepancies, each with actual_input_confirmed=true; this confirms some requested keys were not observed, but does not establish a gameplay cause. No repeated-action candidates were flagged.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2130660800030455s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0122319899965078s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8129547849530354s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.413660430000164s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.2137845429824665s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.0124942169641145s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815674007986672s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.413295965001453s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.214152643980924s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.017037004989106s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.816439386981074s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.616806923004333s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.21789217996411s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.414691851008683s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 17.214670240005944s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 18.014499178971164s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 18.814006222004537s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.614326094975695s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.614468273008242s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.214670794957783s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 23.018826540966984s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.81595982896397s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.621241475979332s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 28.412284190009814s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 29.01158944098279s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.613291203975677s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.21585853700526s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 30.4242566889734s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 31.415052375989035s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 32.21482866699807s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.01549636700656s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.41742992796935s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.21595631499076s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 37.01426781096961s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 37.814676315989345s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 40.41528409597231s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 41.01656426099362s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 41.81831257697195s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.614667173998896s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 43.41674391500419s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.01562431099592s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.814654399000574s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.616545349010266s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 48.61494827095885s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 49.41513297596248s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.01697639800841s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.811500036972575s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.41201844299212s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 52.614921227970626s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 53.612152230984066s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.21010277396999s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.81025472597685s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 55.41122499498306s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.21375227696262s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 58.01063305797288s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 58.81100339995464s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.61067078798078s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 60.4184965500026s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.212241625005845s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.014102850982454s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 63.01493115798803s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.814644136000425s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 66.2161283059977s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 67.01436678500613s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 67.8164451039629s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.6165014669532s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 71.01865455298685s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.81599694897886s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 72.61507591599366s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.21902706398396s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 74.81564603699371s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 75.41163200797746s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 76.00951989699388s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.61043364700163s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.20977588498499s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 78.01036682195263s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 78.81240162899485s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 80.61505474697333s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 81.41613771795528s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 82.21323039196432s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 84.2090931480052s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 84.80890840600478s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 85.40907366195461s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.00997297995491s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.60997637198307s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.40886468399549s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 88.21096372196916s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.01252056396334s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 90.81406916998094s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.62038031895645s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 92.21169678500155s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.0124300319585s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.41242021898506s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.21433881798293s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.01338163396576s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.61187320097815s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 99.2086443399894s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
