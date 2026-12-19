# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_183500_r01_01_asteroid_capitalist

Duration: 100.30s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 2 responses; latency mean/p95/max = 12.808160177490208/16.576470647996757/16.576470647996757 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.4s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.8s across 2 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~93.7s, start_screen ~5.4s.
- **Trace candidates for visual confirmation:** 4 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 12.808160177490208; p95 16.576470647996757; max 16.576470647996757 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.2–6.6s (5.4s):** The evaluation begins on the title/PLAY screen. Left-click input occurred before the sampled transition into gameplay; no visual confirmation of the transition until the next sample.
  - Screenshots: [1.2s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000024.jpg), [6.6s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000132.jpg); actions: left mouse ×2, s + left mouse, ArrowUp+d, a + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 86.6–88.0s (1.4s):** An input-free interval while gameplay is active. It may be intentional observation/waiting: score stayed 770 across nearby samples and no pause/menu screen is visible; no evidence establishes an unintended omission.
  - Screenshots: [84.8s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001696.jpg), [91.6s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001832.jpg); actions: a + left mouse ×2, d, left mouse ×11, ArrowUp+a, w + left mouse, s + left mouse, ArrowLeft, ArrowDown+a, d + left mouse ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 90.0–91.4s (1.4s):** Input-free interval during active gameplay after the score/lives reset; likely observation/waiting, but intent is not established by the trace.
  - Screenshots: [91.6s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001832.jpg), [95.4s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001908.jpg), [84.8s](../episodes/gcastarter-20261219_183500_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001696.jpg); actions: left mouse ×13, w + left mouse, s + left mouse, ArrowLeft, ArrowDown+a, d + left mouse ×3, ArrowLeft+ArrowUp, ArrowUp+w.
  - Cause (unknown): not established.

### Visual summary

Gameplay ran from the title screen, reached score 770 with repeated firing and visible positional/lifecycle changes, then score reset and gameplay continued into a new run. No menus or explicit death/title screen are shown. Deterministic metrics: strategic model 3 requests, 2 responses, 1 unanswered; mean latency 12.808160177490208 s, p95 16.576470647996757 s, max 16.576470647996757 s. Script validation/execution failures and requested/executed discrepancies: zero. Requested left-click signatures match confirmed physical left-button feedback in the supplied action samples.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `exp-strafe-fire-downright`: d+s+left at (0.50, 0.75) for 500ms; selected by the CPU 1 time(s).
- `exp-strafe-fire-center`: a+w+left at (0.50, 0.50) for 500ms; selected by the CPU 1 time(s).
- `exp-fire-evade-down`: s+left at (0.80, 0.50) for 500ms; selected by the CPU 1 time(s).
- `exp-fire-evade-right`: d+left at (0.50, 0.25) for 500ms; selected by the CPU 1 time(s).

## off_line — gcastarter-20261219_183500_r01_02_off_line

Duration: 100.20s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 8.922205580980517/14.793129526951816/14.793129526951816 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.2s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~5.2s across 4 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~91.2s, death_or_restart ~4.2s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 4 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 8.922205580980517; p95 14.793129526951816; max 14.793129526951816 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.6–4.8s (4.2s):** The opening sample is the OFF LINE title screen with “press space to start.” Space was physically observed, and the next sample shows active play.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [4.8s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000096.jpg); actions: ArrowUp+Space, ArrowRight, Space ×2, idle.
  - Cause (unknown): null.
- **death_or_restart 31.4–35.6s (4.2s):** At 31.4s the title/restart screen reappears after active play; Space inputs resume gameplay by the next sample.
  - Screenshots: [31.4s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000628.jpg), [35.6s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000712.jpg); actions: ArrowDown, Space ×4.
  - Cause (unknown): null.
- **no_input_active_gameplay 4.8–6.0s (1.2s):** No physical input was observed during this candidate gap. Adjacent active-gameplay samples show gameplay ongoing; this brief input-free period may be intentional rather than a stall.
  - Screenshots: [4.8s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000096.jpg), [9.4s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000188.jpg), [0.6s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000012.jpg); actions: Space ×10, ArrowUp+Space ×2, ArrowRight, ArrowDown, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×3, idle ×3, ArrowDown+ArrowRight, ArrowDown+Space, ArrowRight+Space, ArrowLeft.
  - Cause (unknown): null.
- **no_input_active_gameplay 44.6–46.2s (1.6s):** No physical input was observed in this gap. Screenshots on both sides show ongoing gameplay and score movement, so it may be intentional waiting rather than a pause or lifecycle screen.
  - Screenshots: [44.0s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000880.jpg), [48.0s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000960.jpg), [39.8s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000000796.jpg); actions: ArrowLeft+Space, Space ×18, ArrowLeft, ArrowRight, ArrowRight+Space, idle ×2, ArrowUp.
  - Cause (unknown): null.
- **no_input_active_gameplay 92.2–93.4s (1.2s):** No physical input was observed; adjacent samples show active play continuing. This short gap may be intentional.
  - Screenshots: [92.0s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000001840.jpg), [95.8s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000001916.jpg), [88.2s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000001764.jpg); actions: Space ×14, ArrowUp+Space ×2, ArrowRight+Space, ArrowDown+Space, idle ×3, ArrowDown+ArrowRight, ArrowDown, ArrowDown+ArrowLeft.
  - Cause (unknown): null.
- **no_input_active_gameplay 94.2–95.4s (1.2s):** No physical input was observed; active gameplay continues across the gap. Evidence does not establish whether this was intentional waiting.
  - Screenshots: [95.8s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000001916.jpg), [92.0s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000001840.jpg), [99.6s](../episodes/gcastarter-20261219_183500_r01_02_off_line_off_line/screenshots/frame-000001992.jpg); actions: Space ×14, ArrowDown+Space, ArrowUp+Space, idle ×3, ArrowDown+ArrowRight, ArrowDown, ArrowDown+ArrowLeft.
  - Cause (unknown): null.

### Visual summary

The episode begins on a title screen, then contains repeated active play interrupted by at least one restart/title screen at 31.4s. Most samples show score or player/lifecycle changes, so the long repeated-Space candidate cannot be characterized as having no visible result. Brief trace-detected no-input gaps occurred during active gameplay; screenshots do not establish they were ineffective rather than intentional. Deterministic metrics report 3/3 strategic responses, mean latency 8.922s, p95/max 14.793s, and no script failures or requested/executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `off-line-idle-1000ms`: idle for 1000ms; selected by the CPU 3 time(s).
- `off-line-idle-2000ms`: idle for 2000ms; selected by the CPU 2 time(s).
