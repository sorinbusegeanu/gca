# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_195531_r01_01_asteroid_capitalist

Duration: 100.30s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 10.049511787326386/10.604905852000229/10.604905852000229 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~93.3s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 2 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 10.049511787326386; p95 10.604905852000229; max 10.604905852000229 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.2–7.0s (5.8s):** Episode begins on the title/instruction screen; no input is recorded during this initial interval. The next sample shows active gameplay, so this is bounded as an initial start-screen interval.
  - Screenshots: [1.2s](../episodes/gcastarter-20261219_195531_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000024.jpg), [7.0s](../episodes/gcastarter-20261219_195531_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000140.jpg); actions: left mouse ×3, s + left mouse, ArrowUp+d.
  - Cause (unknown): not established.
- **other 65.4–67.0s (1.6s):** Score reset from 310 to 0 and lives restore between adjacent gameplay samples, consistent with a death/restart or new run. No restart/title screen is visible, so state is not classified as death_or_restart.
  - Screenshots: [62.2s](../episodes/gcastarter-20261219_195531_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001244.jpg), [67.0s](../episodes/gcastarter-20261219_195531_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001340.jpg); actions: none recorded.
  - Cause (likely): not established.

### Visual summary

Initial title screen lasted until gameplay began. Gameplay produced repeated score gains, followed by a score/lives reset around 66 seconds and a prolonged 0-score period before scoring resumed around 83 seconds. The provided screenshot set contains no explicit menu or death/restart screen. Deterministic trace reports 3/3 strategic responses, mean latency 10.0495 s, p95/max 10.6049 s, and zero script failures or requested/executed discrepancies. Requested left-button signatures match confirmed held-left feedback in the supplied action excerpts; key signatures likewise match observed held keys where reported.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `sweep-fire-and-evade`: a+left at (0.50, 0.50) for 1200ms; w+left at (0.80, 0.50) for 1200ms; d+left at (0.50, 0.50) for 1200ms; selected by the CPU 1 time(s).
- `strafe-fire-nearby-threats`: a+left at (0.50, 0.25) for 1000ms; s+left at (0.50, 0.25) for 1000ms; d+left at (0.50, 0.25) for 1000ms; selected by the CPU 1 time(s).
- `restart-and-fire`: left at (0.50, 0.62) for 50ms; a+w+left at (0.80, 0.50) for 2000ms; selected by the CPU 0 time(s).

## off_line — gcastarter-20261219_195531_r01_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 8.452078441313157/13.63468339596875/13.63468339596875 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.2s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.2s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~91.1s, death_or_restart ~4.2s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 1 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 8.452078441313157; p95 13.63468339596875; max 13.63468339596875 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.6–4.8s (4.2s):** Episode begins on the OFF LINE title/start screen; Space was physically confirmed by the next sample and gameplay began.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [4.8s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000096.jpg); actions: ArrowUp+Space, ArrowRight, Space ×2, idle.
  - Cause (confirmed): not established.
- **death_or_restart 31.4–35.6s (4.2s):** Restart/title screen appeared after active play, showing score 5 and high score 13; subsequent gameplay resumed. Space input occurred during the interval, but screenshot evidence does not establish precisely when death occurred.
  - Screenshots: [31.4s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000628.jpg), [35.6s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000712.jpg); actions: ArrowDown, Space ×4.
  - Cause (likely): not established.
- **no_input_active_gameplay 4.8–6.0s (1.2s):** Trace identifies an input-free interval requiring visual review. The adjacent sample shows active play; score changes from 5 at 4.2s to 4 at 5.2s and then 10 at 6.2s, so the game remained active and this could have been intentional waiting rather than a control failure.
  - Screenshots: [4.8s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000096.jpg), [9.0s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000180.jpg), [0.6s](../episodes/gcastarter-20261219_195531_r01_02_off_line_off_line/screenshots/frame-000000012.jpg); actions: Space ×10, ArrowUp+Space ×2, ArrowRight, ArrowDown, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×3, idle ×3, ArrowDown+ArrowRight, ArrowDown+Space, ArrowRight+Space, ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

Space was physically confirmed at the opening and throughout the trace; requested and confirmed physical input signatures match in the supplied action samples. Deterministic metrics report 3/3 strategic LLM responses, mean latency 8.452s, p95/max 13.635s, with no failures, timeouts, validation/execution failures, or requested/executed discrepancies. Repeated Space actions are not classified as ineffective: screenshots show changing scores, player positions, and lifecycle. The only reported no-input interval is 4.6–6.0s; ongoing score changes support active play but do not establish whether the wait was intentional.

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `off-line-realign-right`: ArrowRight for 400ms; idle for 1000ms; selected by the CPU 1 time(s).
