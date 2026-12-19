# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_192914_r01_01_asteroid_capitalist

Duration: 100.40s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 11.703346247028094/13.981488033023197/13.981488033023197 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.4s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~94.0s, start_screen ~5.4s.
- **Trace candidates for visual confirmation:** 3 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 11.703346247028094; p95 13.981488033023197; max 13.981488033023197 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–6.4s (5.4s):** Title/instructions screen persisted through the first screenshot; a left-click was physically registered but no transition is visible until the next sample, so this may be a slow start rather than a confirmed input failure.
  - Screenshots: [1.0s](../episodes/gcastarter-20261219_192914_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000020.jpg), [6.4s](../episodes/gcastarter-20261219_192914_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000128.jpg); actions: left mouse ×2, s + left mouse, ArrowUp+d, a + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 79.0–80.6s (1.6s):** Trace marks an input-free interval during active play. Score remains 570 across the nearby samples and the scene remains active; this could be intentional waiting, and the supplied samples do not establish why inputs paused.
  - Screenshots: [77.8s](../episodes/gcastarter-20261219_192914_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001556.jpg), [83.6s](../episodes/gcastarter-20261219_192914_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001672.jpg); actions: d + left mouse ×4, left mouse ×7, a + left mouse, ArrowUp+a, w + left mouse ×3, s + left mouse ×4, w, ArrowLeft, ArrowDown.
  - Cause (unknown): not established.

### Visual summary

The episode begins on the title screen, then transitions to active gameplay. Score increases repeatedly through 570, so the frequent repeated left-click actions did produce visible results and should not be labeled ineffective overall. After the score reset to 0 and lives restored between 80.6 and 83.6 seconds, gameplay resumed and score reached 70. The provided samples show no menu, pause overlay, or explicit title/restart screen after active play. Deterministic metrics report strategic latency mean 11.703346247028094 s, p95 13.981488033023197 s, max 13.981488033023197 s; 3/3 responses, no failures/timeouts/invalids, and no script execution failures or requested/executed discrepancies. Confirmed physical-input samples indicate requested left clicks and keys were observed as held; no discrepancy is reported.

### LLM-generated scripts

Proposed: 5; registered: 5; rejected: 0.
- `experiment-fire-strafe-left-cluster`: d+left at (0.25, 0.30) for 400ms; selected by the CPU 1 time(s).
- `experiment-fire-strafe-right-cluster`: d+left at (0.75, 0.45) for 400ms; selected by the CPU 1 time(s).
- `experiment-fire-strafe-right-mid`: d+left at (0.65, 0.45) for 400ms; selected by the CPU 1 time(s).
- `experiment-fire-strafe-down-mid`: s+left at (0.40, 0.55) for 400ms; selected by the CPU 1 time(s).
- `experiment-fire-strafe-toward-rivals`: d+left at (0.65, 0.40) for 400ms; selected by the CPU 1 time(s).

## off_line — gcastarter-20261219_192914_r01_02_off_line

Duration: 100.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 9.608953606996996/10.94947534496896/10.94947534496896 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.4s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.2s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~90.9s, death_or_restart ~4.4s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 1 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 9.608953606996996; p95 10.94947534496896; max 10.94947534496896 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.6–4.8s (4.2s):** The episode begins on the OFF LINE title screen, which instructs the player to press Space; gameplay is active by the next screenshot. Space input is confirmed at 0.3965s.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [4.8s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000000096.jpg); actions: ArrowUp+Space, ArrowRight, Space ×2, idle.
  - Cause (confirmed): The initial title screen requires Space to start, and confirmed Space input follows..
- **death_or_restart 77.4–81.8s (4.4s):** The title/restart screen is visible at 77.4s after active play; gameplay is active again by 81.8s. This is a restart/lifecycle transition, not a menu interval inferred from absent screenshots.
  - Screenshots: [77.4s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000001548.jpg), [81.8s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000001636.jpg); actions: Space ×5.
  - Cause (confirmed): The supplied screenshot explicitly shows the title/restart screen after gameplay, followed by active gameplay..
- **no_input_active_gameplay 4.8–6.0s (1.2s):** A 1.4-second interval had no confirmed physical input. The adjacent screenshots show active gameplay, so this is an input-free active-game interval; intent is undetermined, not evidence of a pause. Score changes from 1 at 4.8s to 2 at 9.0s, though the latter sample is outside the interval.
  - Screenshots: [4.8s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000000096.jpg), [9.0s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000000180.jpg), [0.6s](../episodes/gcastarter-20261219_192914_r01_02_off_line_off_line/screenshots/frame-000000012.jpg); actions: Space ×10, ArrowUp+Space ×2, ArrowRight, ArrowDown, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×3, idle ×3, ArrowDown+ArrowRight, ArrowDown+Space, ArrowRight+Space, ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

The episode starts on a title screen, enters active gameplay, and later shows one title/restart screen before gameplay resumes. The observed 4.6–6.0s input-free interval is bracketed by active gameplay and is not distinguishable as intentional waiting or a pause. Although Space is repeated extensively, visible score, player-position, or lifecycle changes occur across the supplied samples, so the evidence does not support classifying the repeated actions as having no visible result. Deterministic metrics report three strategic requests/responses, mean latency 9.608953606996996s, p95 and max 10.94947534496896s, and no validation, execution, or requested-versus-executed discrepancies.

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `off-line-start-then-hold-center`: Space for 100ms; idle for 5000ms; selected by the CPU 2 time(s).
- `off-line-hold-center-8s`: idle for 8000ms; selected by the CPU 1 time(s).
