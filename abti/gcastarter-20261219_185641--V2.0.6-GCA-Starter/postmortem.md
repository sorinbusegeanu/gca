# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_185641_r01_01_asteroid_capitalist

Duration: 100.30s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 13.431537062026715/18.25500235403888/18.25500235403888 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~12.2s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~80.3s, death_or_restart ~12.2s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 3 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 13.431537062026715; p95 18.25500235403888; max 18.25500235403888 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 2.0–7.8s (5.8s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [2.0s](../episodes/gcastarter-20261219_185641_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000040.jpg), [7.8s](../episodes/gcastarter-20261219_185641_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000156.jpg); actions: left mouse ×3, s + left mouse, ArrowUp+d.
  - Cause (unknown): not established.
- **death_or_restart 66.8–79.0s (12.2s):** Gameplay ended and the post-game screen displayed $410 before a new round began; this is a lifecycle/death transition, not ordinary active play. Inputs during the screen did not immediately restart it; subsequent gameplay is visible at 79.0.
  - Screenshots: [66.8s](../episodes/gcastarter-20261219_185641_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001336.jpg), [72.0s](../episodes/gcastarter-20261219_185641_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001440.jpg), [75.0s](../episodes/gcastarter-20261219_185641_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001500.jpg); actions: ArrowUp, w + left mouse, left mouse ×3.
  - Cause (likely): not established.

### Visual summary

Initial title screen, active gameplay with increasing score, a post-game screen showing $410 followed by a second round, and active play through the end are visible. Most repeated left-button actions coincide with score and/or lifecycle changes, so they are not classified as ineffective. One early stretch has no visible score or clear player/objective change; its cause is unknown. The trace reports 3 strategic requests/responses, no failures, and mean/p95/max latency of 13.4315/18.2550/18.2550 s. Script validation/execution failures and requested-versus-executed discrepancies are zero. Confirmed physical input generally matches requested buttons/keys where feedback is supplied.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: execution 351a611f846d41b3b94d05265ef39162 falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `experiment-sweep-fire-right`: w+left at (0.80, 0.50) for 200ms; a+left at (0.80, 0.50) for 200ms; s+left at (0.80, 0.50) for 200ms; selected by the CPU 1 time(s).
- `experiment-fire-center-strafe`: d+left at (0.50, 0.50) for 200ms; w+left at (0.50, 0.50) for 200ms; a+left at (0.50, 0.50) for 200ms; selected by the CPU 1 time(s).
- `experiment-fire-sweep-upper-right`: a+left at (0.80, 0.25) for 200ms; w+left at (0.80, 0.25) for 200ms; d+left at (0.80, 0.25) for 200ms; selected by the CPU 1 time(s).
- `experiment-fire-sweep-center`: w+left at (0.50, 0.50) for 200ms; a+left at (0.50, 0.50) for 200ms; s+left at (0.50, 0.50) for 200ms; selected by the CPU 1 time(s).

## off_line — gcastarter-20261219_185641_r01_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 7.476779774335834/10.36797860095976/10.36797860095976 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.2s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.2s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~82.1s, death_or_restart ~13.2s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 1 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 7.476779774335834; p95 10.36797860095976; max 10.36797860095976 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.6–4.8s (4.2s):** The episode begins on the title/start screen. Space input is confirmed by execution 9325513c14184e25aab5f4312d0ef7dd; the subsequent sample shows active gameplay.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [4.8s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000096.jpg); actions: ArrowUp+Space, ArrowRight, Space ×2, idle.
  - Cause (confirmed): Episode began at the game's start screen; Space was pressed to begin..
- **death_or_restart 27.6–36.0s (8.4s):** The game transitions from active play to the title/restart screen between these samples. Space actions occurred during the interval, but the supplied evidence does not directly establish the reason for the transition.
  - Screenshots: [27.6s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000552.jpg), [31.8s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000636.jpg), [36.0s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000720.jpg); actions: Space ×4, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 68.2–73.0s (4.8s):** Active gameplay at 65.0 seconds is followed by the title/restart screen at 68.2 seconds. Space actions occurred during this span; the cause of the transition is not directly established.
  - Screenshots: [68.2s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000001364.jpg), [73.0s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000001460.jpg); actions: Space ×4, ArrowDown+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.8–6.0s (1.2s):** A trace-identified input-free interval falls during active play: the game is active at gga-1:off_line:96 and remains active by gga-1:off_line:188. No input was physically observed in executions de895b142d764a04a4e01d3cc18d0bea and efa992513fb447ff8350e9190d8478c1. Gameplay and score continue changing across the interval, so this may have been intentional waiting; screenshots do not establish why input was absent.
  - Screenshots: [4.8s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000096.jpg), [9.4s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000188.jpg), [0.6s](../episodes/gcastarter-20261219_185641_r01_02_off_line_off_line/screenshots/frame-000000012.jpg); actions: Space ×10, ArrowUp+Space ×2, ArrowRight, ArrowDown, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×3, idle ×3, ArrowDown+ArrowRight, ArrowDown+Space, ArrowRight+Space, ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

Gameplay starts promptly after a title screen, then shows two further title/restart intervals between active segments. Repeated Space actions span nearly the episode, but score, player position, or lifecycle visibly changes in the supplied samples, so the candidate repeated actions are not classified as having no visible result. One 1.4-second no-input interval is identified during active play; the screenshots show play continuing, so intentional waiting cannot be ruled out. Deterministic metrics report three strategic requests and responses, mean latency 7.476779774335834 s, p95 and max 10.36797860095976 s, and no failures or requested/executed discrepancies.

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `off-line-start-and-hold-center`: Space for 100ms; idle for 2000ms; selected by the CPU 1 time(s).
- `off-line-start-and-hold-center-longer`: Space for 100ms; idle for 5000ms; selected by the CPU 2 time(s).
