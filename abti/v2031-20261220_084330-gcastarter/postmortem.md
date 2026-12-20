# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist

Duration: 100.88s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 8.941433776278116/10.907660226977896/10.907660226977896 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=2; execution failures=0; confirmed requested/executed discrepancies=42.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~6.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~43.5s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** ~12.5s across 1 interval(s).
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~51.2s, death_or_restart ~43.5s, start_screen ~6.0s.
- **Trace candidates for visual confirmation:** 2 input-free; 10 repeated-action windows.
- **Strategic LLM latency:** mean 8.941433776278116; p95 10.907660226977896; max 10.907660226977896 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 2; execution 0; input discrepancies 42.

### Detected problems

- **start_screen 0.2–6.2s (6.0s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.2s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000124.jpg); actions: left mouse, idle, a + left mouse, d + left mouse ×2.
  - Cause (unknown): not established.
- **death_or_restart 57.4–100.9s (43.5s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [57.4s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001148.jpg), [61.0s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001220.jpg), [64.6s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001292.jpg); actions: d+w + left mouse ×3, w + left mouse ×2.
  - Cause (unknown): not established.
- **repeating_actions_no_visible_result 72.9–85.4s (12.5s):** Repeated left-click-plus-D inputs while the completed-game screen is visible do not change the score or lifecycle. This is a post-completion title/restart screen, not active gameplay; no gameplay progress should be inferred.
  - Screenshots: [75.4s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001508.jpg), [79.0s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001580.jpg), [82.6s](../episodes/v2031-20261220_084330-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001652.jpg); actions: d + left mouse ×5.
  - Cause (unknown): not established.

### Visual summary

The run began at the title screen, entered active gameplay, and earned $460 before returning to a completion/title screen. Early repeated inputs coincided with no visible score or player change across the first sampled gameplay span; later gameplay made progress, so repeated actions during that interval are not labeled ineffective. After completion, the screen remained unchanged despite further inputs and the final no-input interval. Strategic latency metrics were mean 8.941 s, p95 10.908 s, max 10.908 s (7 requests/responses); there were 2 script validation failures and no execution failures. Several requested key/button signatures differed from confirmed physical feedback, but these discrepancies do not directly establish the cause of any visual outcome.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 651e6e9645a44595affffde2e19338b4 cited
- repeating_actions_no_visible_result: unknown execution 77ea08c95a1d49bca226a8d27b57393 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 10; registered: 6; rejected: 4.
- `cpu-sweep-right-fire`: d+left at (0.80, 0.25) for 1000ms; d+left at (0.80, 0.25) for 1000ms; selected by the CPU 88 time(s).
- `cpu-engage-enemies`: d+left at (0.75, 0.30) for 800ms; d+left at (0.75, 0.30) for 800ms; w+left at (0.75, 0.25) for 600ms; selected by the CPU 125 time(s).
- `cpu-evade-and-fire`: a+left at (0.80, 0.30) for 1000ms; w+left at (0.75, 0.20) for 800ms; selected by the CPU 35 time(s).
- `cpu-upper-right-chase-fire`: w+d+left at (0.85, 0.20) for 1500ms; selected by the CPU 15 time(s).
- `cpu-sweep-left-fire`: a+left at (0.20, 0.50) for 1000ms; a+left at (0.20, 0.50) for 1000ms; selected by the CPU 22 time(s).
- `cpu-engage-enemies-left`: a+left at (0.25, 0.30) for 800ms; a+left at (0.25, 0.30) for 800ms; s+left at (0.25, 0.40) for 600ms; selected by the CPU 25 time(s).

### Requested versus executed inputs

- At 1.5963106169947423s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.7996023430023342s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.598061191034503s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.198116130020935s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.002129355038051s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.799700380011927s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.601331484038383s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.197129627049435s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.395575232047122s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.208352256042417s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.03077979304362s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.241280011017807s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.052579051000066s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.523140378005337s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 18.315769984037615s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.1339650900336s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.927657074993476s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 20.528697697038297s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 21.128514592011925s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 21.727936441020574s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 22.347430894034915s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 22.97379793401342s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 23.58466358401347s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 24.19780708901817s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 28.61630434601102s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 33.64345716603566s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 34.260221155011095s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 34.86846838402562s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 35.49504169001011s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 36.09801132103894s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 40.460143253032584s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 45.49857582099503s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 46.10730708803749s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 46.721292019006796s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 51.11210214404855s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 56.09803275001468s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 63.330710530048236s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 67.72247800399782s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 72.74526715604588s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 77.76598381000804s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 82.15969184599817s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 87.22504997404758s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.

## off_line — v2031-20261220_084330-gcastarter_r01_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 3.729072110999065/5.434299207001459/5.434299207001459 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=64.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~11.4s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~3.6s across 3 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~84.1s, death_or_restart ~11.4s, start_screen ~4.4s.
- **Trace candidates for visual confirmation:** 3 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 3.729072110999065; p95 5.434299207001459; max 5.434299207001459 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 64.

### Detected problems

- **start_screen 0.2–4.6s (4.4s):** Initial title screen before gameplay; it displays the start prompt.
  - Screenshots: [0.2s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.6s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000092.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 14.2–18.0s (3.8s):** Restart/title screen after a run, showing score 13 and high score 21; the next sample is active gameplay.
  - Screenshots: [14.2s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000284.jpg), [18.0s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000360.jpg); actions: ArrowRight, Space, idle, ArrowDown, ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 26.2–30.0s (3.8s):** Restart/title screen after a run, showing score 13 and high score 21; the next sample is active gameplay.
  - Screenshots: [26.2s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000524.jpg), [30.0s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000600.jpg); actions: ArrowUp ×2, ArrowDown ×3.
  - Cause (unknown): not established.
- **death_or_restart 52.6–56.4s (3.8s):** Restart/title screen showing score 18 and high score 37, followed by another active run.
  - Screenshots: [52.6s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001052.jpg), [56.4s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001128.jpg); actions: idle ×2, ArrowLeft, ArrowUp, ArrowDown.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.6–5.4s (0.8s):** Trace flags an input-free interval for visual review. Adjacent screenshots show active play; this may be intentional waiting, and score/player state changes across the interval, so no cause is established.
  - Screenshots: [4.6s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000092.jpg), [9.4s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000188.jpg), [0.2s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 41.8–43.0s (1.2s):** Input-free interval lies between active samples; score rises and changes through this region. Intentional waiting cannot be distinguished from inactivity.
  - Screenshots: [43.6s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000872.jpg), [39.2s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000784.jpg), [48.0s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000960.jpg); actions: ArrowLeft+Space, ArrowLeft ×2, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×4, Space ×4, ArrowDown+Space ×2, idle ×3, ArrowLeft+ArrowUp ×2, ArrowUp ×3, ArrowDown ×3, ArrowRight ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 47.6–49.2s (1.6s):** Input-free interval between active screenshots; score changes and player position differs, so it is not a visible no-result period. Intentional waiting is possible.
  - Screenshots: [48.0s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000960.jpg), [52.6s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001052.jpg), [43.6s](../episodes/v2031-20261220_084330-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000872.jpg); actions: ArrowLeft+ArrowUp ×2, ArrowUp ×5, ArrowDown ×3, ArrowRight ×4, ArrowDown+ArrowLeft ×2, Space ×2, idle ×4, ArrowDown+ArrowRight ×2, ArrowLeft ×4, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay was active in several short runs separated by title/restart screens. Player position and score visibly changed across samples, including during the repeated-action candidate window; no repeated-action period is evidenced as having no visible result. Three short trace-flagged input-free intervals occurred during active play, but the screenshots do not establish whether these were intentional waits. Deterministic metrics: strategic LLM 9/9 responses, mean latency 3.729072110999065 s, p95/max 5.434299207001459 s; script validation/execution failures 0. Reported requested-vs-observed discrepancies list missing keys while actual physical input is confirmed, so requested signatures did not always fully match feedback. No direct causal link between those discrepancies and visible outcomes is established.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution d30edd1307ba41bbbdba0bfa3a67138e falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `nav-vertical-along-line`: ArrowUp for 300ms; ArrowDown for 300ms; selected by the CPU 38 time(s).
- `nav-horizontal-along-line`: ArrowRight for 300ms; ArrowLeft for 300ms; selected by the CPU 8 time(s).
- `nav-vertical-along-line-slow`: ArrowUp for 500ms; ArrowDown for 500ms; selected by the CPU 91 time(s).

### Requested versus executed inputs

- At 1.2139269089675508s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.012583920964971s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8134186749812216s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.413193946995307s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.213541011966299s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.013160179951228s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.817151033959817s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.414602494973224s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.215085242001805s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.024770300951786s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.813817958987784s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.616076794976834s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.220145338971633s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.412687529984396s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.012675899954047s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.612368319998495s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 18.2119992809603s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 20.424711053958163s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 22.614843521965668s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 23.42046561895404s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 26.016897864989005s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 27.01276632596273s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.611364772950765s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.614674314972945s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 32.21460049494635s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 33.01467739598593s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.01161940896418s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 37.81072953599505s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 38.61168767500203s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 39.411859466985334s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 39.61524063994875s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 40.61459697794635s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 41.41486230294686s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 43.01544418995036s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 46.01103637495544s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.81128803896718s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 49.2109695369727s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.01129748194944s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 50.81578188796993s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.21238662395626s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 58.01202527497662s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.811373092001304s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 61.61350350896828s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 62.41734354099026s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 66.2106542129768s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 67.01004814397311s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 67.81392901297659s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 70.01082649396267s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 70.81184659694554s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.61438185797306s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 78.8102549679461s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 79.61157312995056s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 82.01376670598984s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 83.60956094699213s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.20913837995613s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.81034934695344s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.61031003895914s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.41527261899319s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 91.21577043394791s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.01763707195641s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 93.41014350694604s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.0092007109779s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 98.80910719698295s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 99.01294260198483s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
