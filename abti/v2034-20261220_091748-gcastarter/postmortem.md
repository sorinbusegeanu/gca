# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2034-20261220_091748-gcastarter_r01_01_asteroid_capitalist

Duration: 100.89s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 6.0332417321106835/7.0633451659814455/7.0633451659814455 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=58.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~34.5s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~61.8s, death_or_restart ~34.5s, start_screen ~4.4s.
- **Trace candidates for visual confirmation:** 6 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 6.0332417321106835; p95 7.0633451659814455; max 7.0633451659814455 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 58.

### Detected problems

- **start_screen 0.2–4.6s (4.4s):** Initial title/instructions screen was present before gameplay began. Play was clicked; gameplay is visible by 4.6 s.
  - Screenshots: [0.2s](../episodes/v2034-20261220_091748-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [4.6s](../episodes/v2034-20261220_091748-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000092.jpg); actions: left mouse, idle, a + left mouse, s + left mouse ×2.
  - Cause (confirmed): Initial title screen before gameplay; click action preceded transition into gameplay..
- **death_or_restart 66.4–100.9s (34.5s):** Gameplay ends and the completed-run title screen appears; the later samples remain on the completion/restart screen. Bounds are approximate between adjacent screenshots.
  - Screenshots: [66.4s](../episodes/v2034-20261220_091748-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001328.jpg), [69.2s](../episodes/v2034-20261220_091748-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001384.jpg), [72.6s](../episodes/v2034-20261220_091748-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001452.jpg); actions: w + left mouse, left mouse ×4.
  - Cause (confirmed): The completion screen explicitly states $310 earned; gameplay has ended..

### Visual summary

Gameplay began after the initial title screen, and score rose to $310 before the game displayed its completed-run title screen. Strategic model latency was mean 6.0332417321106835 s, p95/max 7.0633451659814455 s (9 successful responses). Script validation/execution failures were zero. Requested/observed input discrepancies occurred, but all listed discrepancies report actual physical input confirmed; do not infer failed input from missing requested keys/buttons alone. Repetitive shooting intervals are not labeled as no-result where score or player position visibly changed. The final long idle samples follow the completed-run screen, so they are not active-gameplay no-input problems.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 6; registered: 6; rejected: 0.
- `aim-fire-top-right`: left at (0.80, 0.20) for 300ms; selected by the CPU 23 time(s).
- `aim-fire-mid-right`: left at (0.70, 0.40) for 300ms; selected by the CPU 21 time(s).
- `aim-fire-bottom-right`: left at (0.80, 0.75) for 300ms; selected by the CPU 7 time(s).
- `aim-fire-bottom-left`: left at (0.20, 0.75) for 300ms; selected by the CPU 19 time(s).
- `aim-fire-top-left`: left at (0.20, 0.20) for 300ms; selected by the CPU 12 time(s).
- `aim-fire-mid-left`: left at (0.20, 0.40) for 300ms; selected by the CPU 10 time(s).

### Requested versus executed inputs

- At 1.6157705200021155s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.6166645429912023s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.4180561489774846s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.025926091999281s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.821059867972508s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.623189599020407s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.420353273977526s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.01495156501187s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.214515018975362s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.028616867028177s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 12.85497302399017s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.067399666993879s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 14.871864791028202s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 16.473354823014233s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 17.073585363978054s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 17.873191224003676s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 20.263426870980766s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.262078940984793s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 22.076835670974106s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 22.899129304976668s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 23.690970420022495s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 24.508235787972808s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 25.359188577975146s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 26.161219760018867s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 26.982181939005386s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 30.746622483013198s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 31.543504477012902s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 32.36007171397796s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 34.01698281697463s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 34.826645013992675s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.02373014797922s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 39.02376883599209s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 39.82049371197354s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 41.01354373799404s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.048336901003495s: missing keys ['ArrowUp', 'd'], missing buttons [], wheel mismatch=False.
- At 44.26631608197931s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.
- At 45.07516899902839s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.
- At 46.2815900479909s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 48.48811671999283s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 49.08528559200931s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 50.086665385984816s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 50.877708284009714s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 52.07782353099901s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 52.92527321400121s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 54.52336514298804s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 55.34718537598383s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 56.16040473699104s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 56.929768904985394s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 59.13491340301698s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 61.3272792660282s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 63.80869613500545s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 64.63068320899038s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 65.4404520340031s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 66.67690188001143s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 72.04660687199794s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.28868633299135s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 75.1155462799943s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 75.96189319400582s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.

## off_line — v2034-20261220_091748-gcastarter_r01_02_off_line

Duration: 100.22s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 2.773992676553058/2.9720770239946432/2.9720770239946432 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=105.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~3.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~4.6s across 4 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~92.0s, death_or_restart ~3.8s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 4 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 2.773992676553058; p95 2.9720770239946432; max 2.9720770239946432 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 105.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Observed title/start screen before active play; Space was physically confirmed immediately afterward. Approximate onset bounded by episode start and first active sample.
  - Screenshots: [0.2s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 13.4–17.2s (3.8s):** Score falls from 20 to 1, then recovers after gameplay resumes; likely another death/reset. No supplied screenshot shows a title screen in this interval.
  - Screenshots: [13.4s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000268.jpg), [17.2s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000344.jpg); actions: ArrowDown, ArrowLeft, ArrowRight, ArrowRight+ArrowUp, ArrowDown+ArrowRight.
  - Cause (likely): not established.
- **no_input_active_gameplay 4.4–5.4s (1.0s):** Trace shows no confirmed physical input. Screenshots bracketing the interval show active gameplay and score rises from 5 to 11, so this may be intentional waiting rather than inactivity-related failure.
  - Screenshots: [4.4s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg), [8.8s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000176.jpg), [0.2s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 34.2–35.2s (1.0s):** No physical input is confirmed in this interval; active gameplay is visible on both sides, with score changing from 14 to 20, consistent with intentional waiting on the line.
  - Screenshots: [34.6s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000692.jpg), [39.0s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000780.jpg), [30.2s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000604.jpg); actions: ArrowUp+Space ×3, ArrowDown+ArrowLeft ×2, ArrowLeft ×2, Space ×5, ArrowDown ×2, ArrowUp ×2, idle ×2, ArrowLeft+ArrowUp ×2, ArrowLeft+Space ×4, ArrowRight ×2, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 43.4–45.0s (1.6s):** No confirmed input while gameplay continues; the score decreases from 5 to 2 across the surrounding samples. This is not evidence of a pause or menu.
  - Screenshots: [43.2s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000864.jpg), [48.0s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000960.jpg), [39.0s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000780.jpg); actions: ArrowUp+Space ×4, ArrowLeft+Space ×6, Space ×4, ArrowDown+ArrowRight ×2, ArrowLeft ×2, ArrowUp ×2, idle ×3, ArrowRight ×2, ArrowRight+ArrowUp ×4.
  - Cause (unknown): not established.
- **no_input_active_gameplay 92.4–93.4s (1.0s):** No confirmed physical input, with active gameplay visible around the interval. Score falls from 3 to 0; waiting was not necessarily unintended.
  - Screenshots: [91.0s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001820.jpg), [95.4s](../episodes/v2034-20261220_091748-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001908.jpg); actions: ArrowLeft+Space ×7, Space ×4, ArrowRight+ArrowUp ×7, ArrowDown ×2, idle ×4, ArrowDown+ArrowLeft ×4.
  - Cause (unknown): not established.

### Visual summary

Gameplay repeatedly starts and resets, with several score collapses and brief input-free intervals. The four no-input intervals are not evidence of failure because scores or player state changed around them. Repeated-action candidates likewise coincide with visible outcomes, so they are not concrete no-result problems. Deterministic metrics report 9/9 strategic responses, mean latency 2.774 s, p95/max 2.972 s, with no failures; execution discrepancies are numerous, but supplied action samples confirm physical input in the cited groups and do not establish a specific cause for score resets.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.212717414018698s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0144036190467887s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.812628207029775s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.41429850703571s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.212736844026949s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.012180482037365s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815672531025484s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.413601510052104s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.213822629011702s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.014841647003777s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.814561817038339s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.6164924010518s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.216458801005501s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.412263775011525s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.21092113800114s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 18.0119170670514s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 18.810520974046085s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 19.612841911031865s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.419186383020133s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 22.415020030050073s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.01288812002167s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.612051413045265s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.814953831024468s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.810824967047665s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 25.61209459102247s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.412033273023553s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.21206616901327s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 27.41533404501388s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 28.4112479800242s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 29.21218538703397s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 30.01300216303207s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 30.8158233090071s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.622262335033156s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 32.21422518003965s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 33.21043171000201s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.81044461502461s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.21132951503387s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.012470015033614s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.21577440900728s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 37.21207960305037s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 38.01075968303485s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 38.81083965202561s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 39.610926799010485s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 39.814367943035904s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 40.81608648400288s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.61592937505338s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.21343120303936s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 43.010499172029085s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 45.8102106830338s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.41076930402778s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 47.211216028023046s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.010471906047314s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.811021137051284s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 49.6099974020035s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 50.41421245702077s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 53.009945942030754s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 53.610819501045626s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.210322888044175s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.00962948601227s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.60991827904945s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 57.41005223704269s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 58.00986816902878s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 60.212481029040646s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.81312462704955s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 61.61390660604229s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 62.41330702404957s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.00911417102907s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.80903033004142s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 65.6118712950265s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 66.41046959004598s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 67.20908657903783s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 67.80977441900177s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 68.61028643802274s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 69.41004611400422s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 71.81254568201257s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 72.61142036801903s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 73.21321746200556s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 74.60929482703796s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 75.20936955802608s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 75.80989530304214s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.40926971303998s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.21150607604068s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 79.00914062303491s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 79.81106388900662s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.61527862399817s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 81.41239510703599s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 82.21616595302476s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 83.60882990801474s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.2101420580293s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 84.8099077460356s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 85.01367840304738s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 86.01003460603533s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 86.80915659904713s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 87.60921018302906s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 88.40937297604978s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 88.6130795320496s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 89.60932151699672s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.41524215403479s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.21500378003111s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 92.01287556404714s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 94.60834060102934s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 95.41043750505196s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.20864502701443s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 98.60842409403995s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 99.2089655600139s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
