# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261220_055950_r01_01_asteroid_capitalist

Duration: 122.46s; visual review: `complete`.

### Trace metrics

Strategic LLM: 1 requests; 1 responses; latency mean/p95/max = 82.76157023303676/82.76157023303676/82.76157023303676 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=4.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~14.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~36.3s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~72.0s, death_or_restart ~36.3s, start_screen ~14.0s.
- **Trace candidates for visual confirmation:** 7 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 82.76157023303676; p95 82.76157023303676; max 82.76157023303676 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 4.

### Detected problems

- **start_screen 0.2–14.2s (14.0s):** The title/start screen persisted through multiple no-input intervals and repeated left-button clicks; Play was not activated. Left was physically confirmed but observed held-button feedback was absent on several clicks, so the requested left action did not reliably match confirmed physical feedback. Subsequent gameplay did start, so this was delayed start rather than a failed episode.
  - Screenshots: [0.2s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [3.2s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000064.jpg), [5.8s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000116.jpg); actions: idle ×3, a + left mouse, s + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 86.2–122.5s (36.3s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [86.2s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001724.jpg), [93.2s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001864.jpg); actions: a + left mouse, d+s, ArrowUp+s, left mouse, d+w + left mouse.
  - Cause (unknown): not established.
- **other 0.0–122.5s (122.5s):** The one strategic request took 82.76157023303676s (mean, p95, and max; count 1). No strategic failure, timeout, validation failure, execution failure, or script rejection was reported. This latency is deterministic trace evidence; gameplay nevertheless progressed to completion with $470.
  - Screenshots: [0.2s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [86.2s](../episodes/gcastarter-20261220_055950_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001724.jpg); actions: none recorded.
  - Cause (confirmed): not established.

### Visual summary

Gameplay began after roughly 8 seconds on the title screen, then score climbed from $40 to $470 and the episode reached the completion screen. The repeated left-click periods during gameplay coincided with score, player-position, or lifecycle changes, so they are not classified as actions without visible results. No death/restart screen or in-game menu was observed. The last no-input interval spans a transition to completion and cannot be called active gameplay throughout.

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `reposition-diagonal-fire-center`: d+w+left at (0.80, 0.50) for 350ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 2.0115683989715762s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.026755431958009s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.02651594998315s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 8.424717145971954s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — gcastarter-20261220_055950_r01_02_off_line

Duration: 100.20s; visual review: `complete`.

### Trace metrics

Strategic LLM: 2 requests; 1 responses; latency mean/p95/max = 49.78809950500727/49.78809950500727/49.78809950500727 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~94.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** death_or_restart ~94.6s, start_screen ~5.4s.
- **Trace candidates for visual confirmation:** 2 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 49.78809950500727; p95 49.78809950500727; max 49.78809950500727 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.2–5.6s (5.4s):** Initial title screen displayed before gameplay; Space input was confirmed shortly after the screenshot, but no active gameplay is visible in the supplied samples.
  - Screenshots: [0.2s](../episodes/gcastarter-20261220_055950_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [5.6s](../episodes/gcastarter-20261220_055950_r01_02_off_line_off_line/screenshots/frame-000000112.jpg); actions: idle ×3, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 5.6–100.2s (94.6s):** The title/restart screen is visible again by 5.6s with score 12. The initial active-play interval and death time are not shown, so the screen's return is bounded by the preceding and current samples.
  - Screenshots: [5.6s](../episodes/gcastarter-20261220_055950_r01_02_off_line_off_line/screenshots/frame-000000112.jpg), [10.0s](../episodes/gcastarter-20261220_055950_r01_02_off_line_off_line/screenshots/frame-000000200.jpg), [14.2s](../episodes/gcastarter-20261220_055950_r01_02_off_line_off_line/screenshots/frame-000000284.jpg); actions: idle ×5.
  - Cause (unknown): not established.

### Visual summary

The only visible gameplay-related change is score rising from 0 to 12 between the initial title and the 5.6s sample; at that sample the game is already back at the title/restart screen. From then through episode end, repeated blank chunks leave the screen and score unchanged. No supplied screenshot shows active gameplay, so the long blank-input period is not classified as no-input active gameplay. No directly confirmed cause for the restart or subsequent inactivity.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution 8f98f9780b7248ba977d630472e31bfd falls outside the problem interval

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `restart-space-long`: Space for 600ms; selected by the CPU 0 time(s).
