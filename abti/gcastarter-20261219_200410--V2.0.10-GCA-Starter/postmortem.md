# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_200410_r01_01_asteroid_capitalist

Duration: 180.43s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 8.49221559939906/10.345135990995914/10.345135990995914 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~170.6s, start_screen ~8.8s.
- **Trace candidates for visual confirmation:** 5 input-free; 14 repeated-action windows.
- **Strategic LLM latency:** mean 8.49221559939906; p95 10.345135990995914; max 10.345135990995914 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–9.8s (8.8s):** Title and Play screen remained visible through the first sample; a left-button input is recorded, but no transition to active play is visible until the next screenshot.
  - Screenshots: [1.0s](../episodes/gcastarter-20261219_200410_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000020.jpg), [9.8s](../episodes/gcastarter-20261219_200410_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000196.jpg); actions: left mouse ×2, s + left mouse, ArrowUp+d, w + left mouse.
  - Cause (unknown): not established.

### Visual summary

Gameplay began after the title sample and produced increasing scores in three runs. Two score/life resets are visible at 87.6s and 149.6s, but no death/restart overlay is shown, so their cause is uncertain. Repeated left-click inputs are often accompanied by score gains; deterministic metrics report 5/5 strategic responses, mean latency 8.49221559939906s, p95/max 10.345135990995914s, and no script execution failures or requested/executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution b3e003c3b7ba4c48b658e2fa8348451d falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `kite-fire-aim-right`: a+left at (0.75, 0.50) for 1200ms; selected by the CPU 5 time(s).
- `kite-fire-aim-left`: d+left at (0.25, 0.50) for 1200ms; selected by the CPU 5 time(s).

## blarglike — gcastarter-20261219_200410_r01_02_blarglike

Duration: 227.76s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 11.463632564793807/17.135772439010907/17.135772439010907 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.0s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~48.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~224.2s, start_screen ~3.0s.
- **Trace candidates for visual confirmation:** 142 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 11.463632564793807; p95 17.135772439010907; max 17.135772439010907 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.6–3.6s (3.0s):** Title screen requests a keypress to begin. Gameplay is underway by the next supplied gameplay screenshot.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_200410_r01_02_blarglike_blarglike/screenshots/frame-000000012.jpg), [3.6s](../episodes/gcastarter-20261219_200410_r01_02_blarglike_blarglike/screenshots/frame-000000072.jpg); actions: ArrowDown+ArrowLeft, ArrowRight, ArrowDown+ArrowRight ×3.
  - Cause (unknown): not established.
- **no_input_active_gameplay 179.2–227.8s (48.6s):** The trace records no input after 179.2 s while marking the interval for visual review. The last supplied screenshot still shows active gameplay, not a menu, pause, or lifecycle screen; no later screenshot is supplied to establish a transition or why input stopped. Intentional waiting cannot be ruled out.
  - Screenshots: [179.0s](../episodes/gcastarter-20261219_200410_r01_02_blarglike_blarglike/screenshots/frame-000003580.jpg), [169.4s](../episodes/gcastarter-20261219_200410_r01_02_blarglike_blarglike/screenshots/frame-000003388.jpg); actions: r ×34, ArrowDown, ArrowUp.
  - Cause (unknown): not established.

### Visual summary

The title screen is followed by active gameplay. Score increases once early, then remains at 1 through the sampled episode; movement resumes later, while battery steadily falls. Repeated r inputs are physically confirmed and have no visible score/objective/player result in the cited mid-episode samples. The late input-free interval is uncertain: the final supplied screenshot shows active gameplay, but there is no screenshot after it. Deterministic metrics report 5/5 strategic responses, mean latency 11.463632564793807 s, p95/max 17.135772439010907 s, and zero script failures or requested/executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

## cavebots — gcastarter-20261219_200410_r01_03_cavebots

Duration: 182.48s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 9.73305846840376/17.01331107801525/17.01331107801525 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~181.3s.
- **Trace candidates for visual confirmation:** 82 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 9.73305846840376; p95 17.01331107801525; max 17.01331107801525 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

No concrete gameplay problem was identified from the sampled screenshots.

### Visual summary

The first supplied screenshot already shows active gameplay with a tutorial overlay, not a title/start screen; no menu or death/restart screen appears. Early screenshots show movement and Stone increasing to 1, so those repeated actions are not classified as ineffective. Later sampled intervals repeatedly show a blocked/unreachable cursor and little or no objective progress. The long R and left repetition candidate must be interpreted cautiously: the view changes in many sampled spans, so the entire 179.7 seconds is not labeled ineffective. Trace metrics report 5/5 strategic responses, mean latency 9.73305846840376 s, p95/max 17.01331107801525 s, and zero script failures, rejected scripts, or requested/executed discrepancies. Confirmed physical feedback matches requested left and R signatures in the cited executions; other requested keys are not relevant to these cited intervals. No-input gaps are short, interspersed with confirmed inputs, and screenshots do not establish an extended input-free active-play interval.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `cavebots-pan-west-reacquire-core`: ArrowLeft for 1200ms; selected by the CPU 1 time(s).

## off_line — gcastarter-20261219_200410_r01_04_off_line

Duration: 180.27s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 12.71854814599501/15.717346465971787/15.717346465971787 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~7.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~46.5s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~125.2s, death_or_restart ~46.5s, start_screen ~7.6s.
- **Trace candidates for visual confirmation:** 5 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 12.71854814599501; p95 15.717346465971787; max 15.717346465971787 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–8.6s (7.6s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [1.0s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000000020.jpg), [8.6s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000000172.jpg); actions: ArrowUp+Space, ArrowRight, Space ×3.
  - Cause (unknown): not established.
- **death_or_restart 8.6–39.6s (31.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [8.6s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000000172.jpg), [16.8s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000000336.jpg), [24.6s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000000492.jpg); actions: ArrowRight+Space, ArrowLeft, Space ×2, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 110.4–118.0s (7.6s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [110.4s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000002208.jpg), [118.0s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000002360.jpg); actions: Space ×5.
  - Cause (unknown): not established.
- **death_or_restart 133.6–140.8s (7.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [133.6s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000002672.jpg), [140.8s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000002816.jpg); actions: Space ×4, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 179.6–180.3s (0.7s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [179.6s](../episodes/gcastarter-20261219_200410_r01_04_off_line_off_line/screenshots/frame-000003592.jpg); actions: none recorded.
  - Cause (unknown): not established.

### Visual summary

Title/restart states recur, but active gameplay is also visible for substantial portions of the episode. The score changes frequently—including sharp drops consistent with run resets—so the repeated Space actions cannot generally be labeled as producing no visible result. Brief no-input gaps are bracketed by active gameplay and may be intentional. Deterministic trace metrics report 5/5 strategic responses (mean latency 12.719s, p95/max 15.717s), with zero script validation/execution failures and zero requested-executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 5cf2dc9f48b942278f3f0f8ffe83154 cited
- no_input_active_gameplay: execution 655c0720fb7646a99461410d51bcdd91 falls outside the problem interval
- no_input_active_gameplay: execution caffadb49e7049b7947d3983fbca34aa falls outside the problem interval
- no_input_active_gameplay: execution 5d54ff624e064b40be7ee75929a2a9e4 falls outside the problem interval
- death_or_restart: execution 171df00773824c4fbb3ffac4e050c1ab falls outside the problem interval

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `stay-on-line-2s`: idle for 2000ms; selected by the CPU 5 time(s).
