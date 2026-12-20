# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_202447_r01_01_asteroid_capitalist

Duration: 180.44s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 8.361441990802996/16.873555766011123/16.873555766011123 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~5.6s across 4 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~170.6s, start_screen ~8.8s.
- **Trace candidates for visual confirmation:** 6 input-free; 11 repeated-action windows.
- **Strategic LLM latency:** mean 8.361441990802996; p95 16.873555766011123; max 16.873555766011123 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–9.8s (8.8s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [1.0s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000020.jpg), [9.8s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000196.jpg); actions: left mouse ×2, s + left mouse, ArrowUp+d, w + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 90.2–91.8s (1.6s):** Brief input-free interval during active gameplay. It is not evidence of a stall: the ship remains in gameplay and score is unchanged in nearby samples, while the interval is short and may be intentional waiting.
  - Screenshots: [96.0s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001920.jpg), [85.2s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001704.jpg); actions: a+w, left mouse ×11, ArrowLeft+w, s + left mouse, ArrowRight+d, ArrowUp+d, ArrowLeft+a, d + left mouse ×4, s.
  - Cause (unknown): not established.
- **no_input_active_gameplay 93.8–95.2s (1.4s):** Brief input-free interval amid the score/life reset transition. Screenshots do not establish whether this was intentional waiting or transition time.
  - Screenshots: [96.0s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001920.jpg), [103.2s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002064.jpg), [85.2s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001704.jpg); actions: left mouse ×12, d + left mouse ×5, s, w + left mouse, ArrowDown, a + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 117.0–118.0s (1.0s):** Short input-free interval; gameplay is active around this time and score advances from 70 to 120 across nearby samples, consistent with brief intentional waiting rather than an inactive game.
  - Screenshots: [118.6s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002372.jpg), [111.0s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002220.jpg), [126.2s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002524.jpg); actions: left mouse ×5, a+w ×2, d + left mouse ×3, ArrowLeft+a ×2, idle ×2, ArrowLeft, s + left mouse ×3, ArrowUp+a, ArrowRight+ArrowUp ×2, ArrowDown+ArrowRight, a + left mouse ×2, a+s, d+s, ArrowRight+s.
  - Cause (unknown): not established.
- **no_input_active_gameplay 145.2–146.8s (1.6s):** Short input-free interval during active play; neighboring screenshots show active gameplay, but no direct evidence that the pause caused the subsequent reset.
  - Screenshots: [150.2s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000003004.jpg), [140.4s](../episodes/gcastarter-20261219_202447_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002808.jpg); actions: left mouse ×17, d + left mouse, ArrowUp+s, w + left mouse, s, ArrowRight+a, a+s.
  - Cause (unknown): not established.

### Visual summary

Title screen is visible initially; gameplay then earns points and repeatedly loses a run, with score/lives resets around 92–96 s and 147–150 s. A third low-scoring run begins before the episode ends. No menu is shown. Input feedback confirms the sampled requested controls, with no execution discrepancies. Strategic LLM metrics: 5/5 responses, mean latency 8.361441990802996 s, p95 16.873555766011123 s, max 16.873555766011123 s; script validation/execution failures and requested/executed discrepancies are all zero. Brief input-free windows occur during active play and could be intentional; sampled results do not establish them as harmful. Many repeated left clicks overlap ongoing score gains, so they are not classified as ineffective.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 2307a0eb9a084c5292708c49945ec558 falls outside the problem interval
- death_or_restart: execution 82f95df2890e473e885eb238766f382a falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `experiment-strafe-fire-center`: a+left at (0.50, 0.50) for 200ms; d+left at (0.50, 0.75) for 200ms; w+left at (0.80, 0.50) for 200ms; s+left at (0.80, 0.75) for 200ms; selected by the CPU 5 time(s).

## blarglike — gcastarter-20261219_202447_r01_02_blarglike

Duration: 226.73s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 10.69761310000904/11.83449382300023/11.83449382300023 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.0s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~47.1s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~222.7s, start_screen ~3.0s.
- **Trace candidates for visual confirmation:** 141 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 10.69761310000904; p95 11.83449382300023; max 11.83449382300023 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–4.0s (3.0s):** Title screen with “Press Any Key to Begin!” appears before gameplay. The sampled interval is bounded by the episode start and first screenshot.
  - Screenshots: [1.0s](../episodes/gcastarter-20261219_202447_r01_02_blarglike_blarglike/screenshots/frame-000000020.jpg), [4.0s](../episodes/gcastarter-20261219_202447_r01_02_blarglike_blarglike/screenshots/frame-000000080.jpg); actions: ArrowRight ×2, ArrowDown+ArrowLeft, ArrowDown+ArrowRight ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 179.6–226.7s (47.1s):** Trace reports no input for this interval. Active gameplay remains visible at the last sampled frame, and no completion, menu, or lifecycle screen is supplied to explain the gap; intentional waiting cannot be determined.
  - Screenshots: [179.4s](../episodes/gcastarter-20261219_202447_r01_02_blarglike_blarglike/screenshots/frame-000003588.jpg), [169.8s](../episodes/gcastarter-20261219_202447_r01_02_blarglike_blarglike/screenshots/frame-000003396.jpg); actions: r ×33, ArrowDown ×2, ArrowUp.
  - Cause (unknown): not established.

### Visual summary

The episode begins on a title screen and enters gameplay by 4.0 s. Score increases to 1 by 11.4 s, after which sampled score and player position largely stagnate despite repeated confirmed `r` inputs; brief directional inputs produce some visible movement and battery loss. No restart or menu screen is shown. Deterministic metrics report 5/5 strategic responses, mean latency 10.69761310000904 s, p95 11.83449382300023 s, max 11.83449382300023 s, and no script failures or requested/executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 9; registered: 9; rejected: 0.
- `experiment-down-down`: ArrowDown for 200ms; ArrowDown for 200ms; selected by the CPU 1 time(s).
- `experiment-left-left`: ArrowLeft for 200ms; ArrowLeft for 200ms; selected by the CPU 1 time(s).
- `experiment-down-once`: ArrowDown for 1000ms; selected by the CPU 1 time(s).
- `experiment-right-once`: ArrowRight for 1000ms; selected by the CPU 1 time(s).
- `experiment-left-then-down`: ArrowLeft for 1000ms; ArrowDown for 1000ms; selected by the CPU 1 time(s).
- `experiment-left-left-down`: ArrowLeft for 1000ms; ArrowLeft for 1000ms; ArrowDown for 1000ms; selected by the CPU 1 time(s).
- `experiment-left-down-paced`: ArrowLeft for 1200ms; ArrowDown for 1200ms; selected by the CPU 1 time(s).
- `probe-down-wait`: ArrowDown for 1200ms; selected by the CPU 1 time(s).
- `probe-left-wait`: ArrowLeft for 1200ms; selected by the CPU 1 time(s).

## cavebots — gcastarter-20261219_202447_r01_03_cavebots

Duration: 182.50s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 10.82433204120025/16.829072418040596/16.829072418040596 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~181.1s.
- **Trace candidates for visual confirmation:** 76 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 10.82433204120025; p95 16.829072418040596; max 16.829072418040596 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

No concrete gameplay problem was identified from the sampled screenshots.

### Visual summary

Gameplay was active from the first supplied screenshot; no title, menu, death, or restart screen is shown. Inputs and scenes indicate prolonged attempts to dig at invalid/unreachable targets, followed later by successful excavation: stone increases to 3, then 4 and 5, and the final sample says dig complete. The trace reports 5/5 strategic requests answered, mean latency 10.82433204120025s, p95/max 16.829072418040596s, and zero validation, execution, or requested/executed discrepancies. Confirmed physical feedback matches the requested sampled actions, including left held and R held; no discrepancy is reported. Screenshot sampling is sparse, so problem boundaries are approximate.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution 9204610fb25b4863b215105eb1b5530e falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 9; registered: 9; rejected: 0.
- `cavebots-dig-patrol-block`: left at (0.37, 0.47) for 100ms; selected by the CPU 1 time(s).
- `cavebots-move-into-cleared-cave`: right at (0.50, 0.60) for 100ms; selected by the CPU 2 time(s).
- `cavebots-move-core-left`: right at (0.46, 0.63) for 100ms; selected by the CPU 1 time(s).
- `cavebots-dig-adjacent-to-core`: left at (0.50, 0.61) for 100ms; selected by the CPU 1 time(s).
- `cavebots-move-core-to-tunnel`: right at (0.74, 0.78) for 100ms; selected by the CPU 2 time(s).
- `cavebots-dig-reachable-tunnel-edge`: left at (0.70, 0.78) for 100ms; selected by the CPU 1 time(s).
- `cavebots-move-core-to-visible-tunnel`: right at (0.72, 0.47) for 100ms; selected by the CPU 1 time(s).
- `cavebots-dig-from-open-tunnel`: left at (0.52, 0.40) for 100ms; selected by the CPU 2 time(s).
- `cavebots-build-generator-at-hard-terrain`: q at (0.50, 0.49) for 200ms; selected by the CPU 1 time(s).

## off_line — gcastarter-20261219_202447_r01_04_off_line

Duration: 180.25s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 7.706425341404975/11.203302906011231/11.203302906011231 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~15.4s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~3.8s across 3 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~156.2s, death_or_restart ~15.4s, start_screen ~8.0s.
- **Trace candidates for visual confirmation:** 5 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 7.706425341404975; p95 11.203302906011231; max 11.203302906011231 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.6–8.6s (8.0s):** The episode begins on the OFF LINE title screen prompting Space to start; the first screenshot is before active gameplay.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000012.jpg), [8.6s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000172.jpg); actions: ArrowUp+Space, ArrowRight, Space ×2, ArrowRight+Space.
  - Cause (unknown): not established.
- **death_or_restart 32.6–40.2s (7.6s):** A later title/restart screen appears after the active-play samples. Treating screenshot samples as bounds, it persists through the 32.6 s sample; Space input is confirmed during the preceding interval, but the trace does not establish what triggered the transition or why restarting took this long.
  - Screenshots: [32.6s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000652.jpg), [40.2s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000804.jpg); actions: Space ×3, ArrowLeft, ArrowLeft+Space.
  - Cause (unknown): not established.
- **death_or_restart 48.2–56.0s (7.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [48.2s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000964.jpg), [56.0s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000001120.jpg); actions: Space ×4, ArrowUp+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 41.2–43.0s (1.8s):** No physical input was confirmed. Samples bracket a transition from active gameplay toward a restart screen, so the gap may include lifecycle change or intentional waiting; active state throughout is not established.
  - Screenshots: [40.2s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000804.jpg), [48.2s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000964.jpg), [32.6s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000000652.jpg); actions: Space ×14, ArrowDown+ArrowLeft ×3, ArrowLeft+Space, ArrowLeft ×2, idle ×2, ArrowDown, ArrowRight.
  - Cause (unknown): not established.
- **no_input_active_gameplay 101.0–102.0s (1.0s):** No physical input was confirmed; this could be intentional waiting. Nearby screenshots show active gameplay before and after, but do not resolve the state during the interval.
  - Screenshots: [101.0s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000002020.jpg), [109.0s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000002180.jpg), [93.8s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000001876.jpg); actions: Space ×21, ArrowLeft+Space, idle, ArrowDown+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 126.8–127.8s (1.0s):** No physical input was confirmed; this could be intentional waiting. Nearby screenshots show active gameplay, but the interval itself is not visually sampled.
  - Screenshots: [124.8s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000002496.jpg), [133.0s](../episodes/gcastarter-20261219_202447_r01_04_off_line_off_line/screenshots/frame-000002660.jpg); actions: Space ×21, ArrowDown, idle, ArrowDown+ArrowRight, ArrowUp.
  - Cause (unknown): not established.

### Visual summary

The episode starts on a title screen and includes two later title/restart screens. Gameplay repeatedly resumes and shows score and player-position changes, so the repeated Space actions cannot be labeled as having no visible result. No menus are visible. Trace metrics report 5/5 strategic responses, mean latency 7.706425341404975 s, p95/max 11.203302906011231 s, and zero validation or execution failures/discrepancies. No-input windows are brief and may be intentional; the available screenshots do not confirm that active gameplay persisted throughout them.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 8e0df8df802c4348ba58a8718cf495c9 falls outside the problem interval

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `off-line-hold-still-1000ms`: idle for 1000ms; selected by the CPU 1 time(s).
- `off-line-right-pulse-100ms`: ArrowRight for 100ms; selected by the CPU 1 time(s).
- `off-line-left-pulse-100ms`: ArrowLeft for 100ms; selected by the CPU 1 time(s).
