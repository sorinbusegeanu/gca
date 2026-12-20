# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_221127_r01_01_asteroid_capitalist

Duration: 600.33s; visual review: `complete`.

### Trace metrics

Strategic LLM: 16 requests; 16 responses; latency mean/p95/max = 15.236155852126103/33.232590735016856/33.232590735016856 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=2.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~19.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~94.7s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~485.4s, death_or_restart ~94.7s, start_screen ~19.0s.
- **Trace candidates for visual confirmation:** 29 input-free; 23 repeated-action windows.
- **Strategic LLM latency:** mean 15.236155852126103; p95 33.232590735016856; max 33.232590735016856 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 2.

### Detected problems

- **start_screen 1.2–20.2s (19.0s):** Episode begins on the title/instructions screen; gameplay has not started yet. The left-click input is not shown to change the screen by the 1.2 s sample.
  - Screenshots: [1.2s](../episodes/gcastarter-20261219_221127_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000024.jpg), [20.2s](../episodes/gcastarter-20261219_221127_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000404.jpg); actions: idle ×3, left mouse ×2.
  - Cause (unknown): not established.
- **death_or_restart 505.6–600.3s (94.7s):** Post-game title/reward screen appears by 505.6 s, showing $410 earned, and remains through the final screenshot. This is a lifecycle/end screen, not active gameplay or an input-free gameplay problem.
  - Screenshots: [505.6s](../episodes/gcastarter-20261219_221127_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000010112.jpg), [599.8s](../episodes/gcastarter-20261219_221127_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000011996.jpg); actions: left mouse ×2, ArrowLeft, ArrowLeft+a, ArrowLeft+s.
  - Cause (unknown): not established.

### Visual summary

Started on the title screen, then played actively through several score resets and visible score gains; no repeated-action span qualifies as having no result because sampled gameplay shows score changes. There are two extended confirmed-input gaps amid active-game samples, including a long 151.2–195.4 s gap where score stayed at 620. Gameplay ended on a reward/title screen by 505.6 s ($410 earned), which persisted to the end. Deterministic trace metrics: strategic model 16/16 responses, mean latency 15.236155852126103 s, p95/max 33.232590735016856 s; no script validation/execution failures. Two requested left-button discrepancies were recorded with actual input confirmed (51c0ff52be164c87825f3daa4c284cd3, 47949334319040f0afedde9d83c714bb); do not infer causation from them. The sparse screenshots do not show a menu or pause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution 1a7ac3aa4bd747c7afe8d488691f4310 falls outside the problem interval
- death_or_restart: execution 277e7ef7161e458b8d63d4e86f6d67da falls outside the problem interval
- death_or_restart: execution 990d800d0806422eb04ba3b64f592c0e falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `evasive-fire-sweep`: a+left at (0.25, 0.50) for 500ms; d+left at (0.75, 0.50) for 500ms; selected by the CPU 21 time(s).

### Requested versus executed inputs

- At 3.014778185985051s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.250493441009894s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## blarglike — gcastarter-20261219_221127_r01_02_blarglike

Duration: 763.83s; visual review: `complete`.

### Trace metrics

Strategic LLM: 17 requests; 17 responses; latency mean/p95/max = 21.223462660184047/57.68206309800735/57.68206309800735 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~763.4s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** start_screen ~763.4s.
- **Trace candidates for visual confirmation:** 1 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 21.223462660184047; p95 57.68206309800735; max 57.68206309800735 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.4–763.8s (763.4s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.4s](../episodes/gcastarter-20261219_221127_r01_02_blarglike_blarglike/screenshots/frame-000000008.jpg), [26.4s](../episodes/gcastarter-20261219_221127_r01_02_blarglike_blarglike/screenshots/frame-000000528.jpg), [52.6s](../episodes/gcastarter-20261219_221127_r01_02_blarglike_blarglike/screenshots/frame-000001052.jpg); actions: idle ×5.
  - Cause (unknown): not established.

### Visual summary

All supplied screenshots show the game’s title screen with “Press Any Key to Begin!”; there is no sampled active gameplay, menu, or post-game death/restart screen. During the sampled span, 1,499 repeated empty-input executions were recorded, with no confirmed physical input observations. Reported deterministic metrics: 17/17 strategic LLM responses, mean latency 21.223462660184047 s, p95/max 57.68206309800735 s; zero script validation/execution failures and zero requested/executed discrepancies. Score samples remain 0.0. No input-free active-gameplay interval can be identified.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: execution 30d176ec3fd240498b2bbe67a8bb422e falls outside the problem interval

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `begin-and-enter-garden`: ArrowUp for 200ms; selected by the CPU 0 time(s).
- `sweep-garden-right`: ArrowRight for 200ms; ArrowDown for 200ms; ArrowRight for 200ms; selected by the CPU 0 time(s).

## cavebots — gcastarter-20261219_221127_r01_03_cavebots

Duration: 600.38s; visual review: `complete`.

### Trace metrics

Strategic LLM: 19 requests; 19 responses; latency mean/p95/max = 9.995832562994972/22.708339962991886/22.708339962991886 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=45.

### Post-mortem analysis checklist

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** ~509.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~88.6s, death_or_restart ~509.6s.
- **Trace candidates for visual confirmation:** 49 input-free; 2 repeated-action windows.
- **Strategic LLM latency:** mean 9.995832562994972; p95 22.708339962991886; max 22.708339962991886 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 45.

### Detected problems

- **death_or_restart 90.8–600.4s (509.6s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [90.8s](../episodes/gcastarter-20261219_221127_r01_03_cavebots_cavebots/screenshots/frame-000001816.jpg), [101.2s](../episodes/gcastarter-20261219_221127_r01_03_cavebots_cavebots/screenshots/frame-000002024.jpg); actions: left mouse ×3, idle ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 18.8–20.8s (2.0s):** Between sampled frames, repeated empty-input chunks were issued with no confirmed physical input. The scene remains active; this appears to be intentional waiting/idle action rather than a menu or lifecycle screen, and no visible progress occurs across these samples.
  - Screenshots: [18.6s](../episodes/gcastarter-20261219_221127_r01_03_cavebots_cavebots/screenshots/frame-000000372.jpg), [22.6s](../episodes/gcastarter-20261219_221127_r01_03_cavebots_cavebots/screenshots/frame-000000452.jpg), [14.6s](../episodes/gcastarter-20261219_221127_r01_03_cavebots_cavebots/screenshots/frame-000000292.jpg); actions: idle ×24, left mouse ×6.
  - Cause (likely): not established.

### Visual summary

The supplied frames show active play immediately, followed by repeated ineffective inputs and prolonged idle/no-confirmed-input portions. There is modest energy accumulation but no excavation or bot creation, and defeat is visible by 181.6 s. Deterministic metrics report 19/19 strategic responses with mean latency 9.9958 s, p95/max 22.7083 s; 0 script validation/execution failures; many requested left-button actions have the left button missing despite actual input confirmation. The failure mechanism is not directly proven by these metrics or screenshots.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: cited screenshots do not overlap the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 4.038503387011588s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.093835495994426s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 8.492781813023612s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 10.509269208996557s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 12.511176394007634s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 14.506798261019867s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 16.510410581016913s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 18.52142886200454s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 20.525268359982874s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 22.518666395975742s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 24.524355194007512s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 26.525442751997616s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.52652068802854s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 30.534706211998127s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 32.53443960699951s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 34.53205797099508s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.53413205401739s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.533953909005504s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.530181464971974s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.53228319401387s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.529776223003864s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.531769355002325s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 48.53129318001447s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 50.53852693998488s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 52.53621816000668s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 54.54030056699412s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 56.53527034702711s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 58.53733217500849s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.53164098999696s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 62.52820011699805s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 64.93194024497643s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 66.94857418298488s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 68.94853737798985s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 70.95019375701668s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.95408732397482s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 74.95638383302139s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 76.95525883499067s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 78.95586219697725s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 80.952999680012s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 82.95579485897906s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 84.95435904798796s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 86.95046821300639s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 88.95611422497313s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 90.94711574201938s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 92.94711967901094s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — gcastarter-20261219_221127_r01_04_off_line

Duration: 600.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 19 requests; 19 responses; latency mean/p95/max = 6.547573941790401/15.960120218980592/15.960120218980592 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=1.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~28.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~570.9s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** death_or_restart ~570.9s, start_screen ~28.6s.
- **Trace candidates for visual confirmation:** 4 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 6.547573941790401; p95 15.960120218980592; max 15.960120218980592 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 1.

### Detected problems

- **start_screen 0.6–29.2s (28.6s):** Initial title screen shown before gameplay; a Space press is confirmed at 0.399 s, but the title remains at the 0.6 s sample. The later active score samples indicate gameplay subsequently began.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_221127_r01_04_off_line_off_line/screenshots/frame-000000012.jpg), [29.2s](../episodes/gcastarter-20261219_221127_r01_04_off_line_off_line/screenshots/frame-000000584.jpg); actions: idle ×3, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 29.2–600.1s (570.9s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [29.2s](../episodes/gcastarter-20261219_221127_r01_04_off_line_off_line/screenshots/frame-000000584.jpg), [55.0s](../episodes/gcastarter-20261219_221127_r01_04_off_line_off_line/screenshots/frame-000001100.jpg), [81.0s](../episodes/gcastarter-20261219_221127_r01_04_off_line_off_line/screenshots/frame-000001620.jpg); actions: idle ×5.
  - Cause (unknown): not established.

### Visual summary

The initial screen is a start screen. Score samples show brief gameplay with score rising from 0 to 12 by 3.2 s, then falling and returning to a title/restart screen by 18.2 s. Every supplied screenshot from 29.2 s onward shows that restart screen and score 8; repeated empty-input actions continue for almost the remainder of the episode. No screenshots show active gameplay, so the long no-input trace intervals cannot be labeled as no-input active gameplay. Strategic LLM metrics are deterministic: 19/19 responses, zero failures/timeouts/invalid responses, mean latency 6.547573941790401 s, p95 and max 15.960120218980592 s. One requested-executed discrepancy reports missing Space, elapsed 16.414668845012784 s, actual_input_confirmed true.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 12ab638a2d3b47459d5b6eaf2be6d9cb falls outside the problem interval
- repeating_actions_no_visible_result: execution 88237043fd994d4eb85c3a6f26293287 falls outside the problem interval

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `off-line-restart-hold`: Space for 500ms; selected by the CPU 0 time(s).
- `off-line-hold-line`: idle for 2000ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 16.414668845012784s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
