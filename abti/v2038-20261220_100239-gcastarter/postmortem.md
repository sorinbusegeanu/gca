# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist

Duration: 100.82s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 5.134643644993452/7.8612926520290785/7.8612926520290785 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=62.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~18.0s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~76.8s, death_or_restart ~18.0s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 3 input-free; 11 repeated-action windows.
- **Strategic LLM latency:** mean 5.134643644993452; p95 7.8612926520290785; max 7.8612926520290785 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 62.

### Detected problems

- **start_screen 0.2–6.0s (5.8s):** Initial title screen was present before gameplay began. A left-click was executed, but the first screenshot still shows the Play screen; gameplay is visible by the next sample.
  - Screenshots: [0.2s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.0s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000120.jpg); actions: left mouse, idle, a + left mouse, d + left mouse ×2.
  - Cause (unknown): not established.
- **death_or_restart 56.8–74.8s (18.0s):** Between the active sample at 69.6 and the active sample at 74.8, score resets from 450 to 0 and lives return to eight, indicating a death/restart transition. The screenshots do not show the transition screen itself.
  - Screenshots: [56.8s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001136.jpg), [61.2s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001224.jpg), [65.8s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001316.jpg); actions: d + left mouse ×2, left mouse ×2, s + left mouse.
  - Cause (likely): not established.
- **other 0.0–100.8s (100.8s):** Deterministic metrics report 9 strategic requests and 9 responses, with mean latency 5.134643644993452 s, p95 7.8612926520290785 s, and max 7.8612926520290785 s. No failed, timed-out, invalid, or unanswered requests; no script validation or execution failures. The supplied discrepancies all confirm some physical input, but requested inputs were not fully observed (missing keys/buttons). Requested moves such as WASD are inconsistent with the title-screen instruction, which says WASD or arrow keys; the trace does not establish this as the cause of any visual result.
  - Screenshots: [0.2s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.0s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000120.jpg), [74.8s](../episodes/v2038-20261220_100239-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001496.jpg); actions: a + left mouse ×2, s + left mouse.
  - Cause (unknown): not established.

### Visual summary

Gameplay was active and score increased at multiple samples, including to $450 before a post-completion screen. It then resumed with a reset score and continued to $240 by the final sample. The trace's repeated-action candidates cannot be labeled as having no visible result because scores and/or player positions visibly changed across the sampled gameplay. Two short input-free intervals are flagged during active play and may reflect intentional waiting. Input discrepancies confirm physical input but also show that some requested keys/buttons were absent; they do not directly establish the cause of gameplay outcomes.

### LLM-generated scripts

Proposed: 14; registered: 14; rejected: 0.
- `aim-right-fire`: left at (0.80, 0.50) for 300ms; selected by the CPU 6 time(s).
- `aim-up-fire`: left at (0.50, 0.20) for 300ms; selected by the CPU 8 time(s).
- `aim-down-fire`: left at (0.50, 0.80) for 300ms; selected by the CPU 8 time(s).
- `aim-left-fire`: left at (0.20, 0.50) for 300ms; selected by the CPU 4 time(s).
- `fly-right-fire`: d+left at (0.80, 0.50) for 300ms; selected by the CPU 8 time(s).
- `fly-up-fire`: w+left at (0.50, 0.20) for 300ms; selected by the CPU 4 time(s).
- `fly-down-fire`: s+left at (0.50, 0.80) for 300ms; selected by the CPU 4 time(s).
- `fly-left-fire`: a+left at (0.20, 0.50) for 300ms; selected by the CPU 4 time(s).
- `aim-right-fire-hold`: left at (0.80, 0.50) for 1000ms; selected by the CPU 89 time(s).
- `aim-up-fire-hold`: left at (0.50, 0.20) for 1000ms; selected by the CPU 22 time(s).
- `aim-down-fire-hold`: left at (0.50, 0.80) for 1000ms; selected by the CPU 0 time(s).
- `fly-right-fire-hold`: d+left at (0.80, 0.50) for 1000ms; selected by the CPU 77 time(s).
- `fly-up-fire-hold`: w+left at (0.50, 0.20) for 1000ms; selected by the CPU 0 time(s).
- `fly-down-fire-hold`: s+left at (0.50, 0.80) for 1000ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.5830628470284864s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.584858438000083s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.38549440499628s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 5.994869259011466s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.79193673201371s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.585961215023417s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.39155474602012s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.380477781989612s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.595379665028304s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.415104658983182s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.206716109008994s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.425133505021222s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.247013868996873s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.710050232999492s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 18.48650139797246s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 19.084659938002005s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 27.028704766999s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 27.804026401019655s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 33.636145177006256s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.81912831601221s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.01875477202702s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.61240569502115s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 42.832525609002914s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 43.64078114199219s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 44.47046764299739s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 46.84923401201377s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 49.05092113802675s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 49.855972983001266s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 51.04489827097859s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.86361222103005s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 52.65561793302186s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.880205678986385s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 54.71428574400488s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 56.905052297981456s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 59.107308181992266s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.69688170298468s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 61.49887042801129s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 63.58247768401634s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 64.37881974002812s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 64.9885955969803s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.17487576900749s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.37158648198238s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 71.36371639702702s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 72.18036993598798s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 73.36722607002594s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 74.18719111499377s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 75.01275580900256s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 77.38575183297507s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 79.58155990199884s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 82.3891915709828s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 83.60230064200005s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 84.86629849200835s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 87.0325662199757s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 89.23571173200617s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 90.03702123998664s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.05032473400934s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 92.83914907602593s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 93.6375084510073s: missing keys ['ArrowDown', 'd'], missing buttons [], wheel mismatch=False.
- At 94.46214300300926s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 96.831473681028s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 99.0359868889791s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 99.83111827197718s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.

## off_line — v2038-20261220_100239-gcastarter_r01_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 9 requests; 9 responses; latency mean/p95/max = 2.7864995798898033/3.024634136003442/3.024634136003442 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=90.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.6s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~9.4s across 8 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~82.5s, death_or_restart ~13.6s, start_screen ~3.8s.
- **Trace candidates for visual confirmation:** 9 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 2.7864995798898033; p95 3.024634136003442; max 3.024634136003442 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 90.

### Detected problems

- **start_screen 0.2–4.0s (3.8s):** Title screen with “press space to start”; gameplay is active by the next sample. A Space input was confirmed near the start, followed by an interval of empty-key actions before the active-play screenshot.
  - Screenshots: [0.2s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.0s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000080.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 78.4–82.6s (4.2s):** A restart/title screen follows active play and persists in the next sample; subsequent gameplay is visible at 90.8 s. There are requested actions in between, but this trace does not show evidence that they caused the lifecycle transition.
  - Screenshots: [78.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001568.jpg), [82.6s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001652.jpg); actions: Space, idle, ArrowDown+ArrowLeft ×3.
  - Cause (unknown): not established.
- **death_or_restart 86.4–95.8s (9.4s):** A restart/title screen follows active play and persists in the next sample; subsequent gameplay is visible at 90.8 s. There are requested actions in between, but this trace does not show evidence that they caused the lifecycle transition.
  - Screenshots: [86.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001728.jpg), [90.8s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001816.jpg), [95.8s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001916.jpg); actions: ArrowDown+ArrowLeft, ArrowUp ×2, idle, ArrowLeft+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.2–5.4s (1.2s):** The sampled no-input interval lies between active-play screenshots and is bounded by the adjacent samples. No input is documented during this period; it may be intentional, and the visual samples do not establish why it occurred.
  - Screenshots: [4.0s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000080.jpg), [8.6s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000172.jpg), [0.2s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 16.0–17.2s (1.2s):** No-input interval occurs across active gameplay; the score/indicator and player state change across adjacent samples, so this is not a menu or restart pause. Intentional waiting cannot be ruled out.
  - Screenshots: [16.6s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000332.jpg), [13.0s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000260.jpg), [21.0s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000420.jpg); actions: ArrowLeft ×4, ArrowDown+ArrowRight ×4, ArrowLeft+Space ×4, ArrowUp ×3, ArrowDown, ArrowRight, Space, idle ×4, ArrowDown+Space ×2, ArrowUp+Space ×2, ArrowLeft+ArrowUp ×2, ArrowRight+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 23.4–24.6s (1.2s):** No-input interval is between active-play samples. Player/indicator state changes over the surrounding samples; no evidence establishes whether the gap was intentional.
  - Screenshots: [25.2s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000504.jpg), [21.0s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000420.jpg), [29.6s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000592.jpg); actions: ArrowUp+Space ×2, idle ×3, ArrowLeft+Space ×2, ArrowUp ×4, ArrowLeft+ArrowUp ×4, ArrowRight+Space ×2, Space ×2, ArrowRight ×2, ArrowRight+ArrowUp ×4, ArrowDown+Space ×2, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **no_input_active_gameplay 34.2–35.4s (1.2s):** No-input interval during ongoing gameplay, bounded by active-play screenshots; possible intentional wait, with no direct evidence for a cause.
  - Screenshots: [33.8s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000676.jpg), [38.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000768.jpg), [29.6s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000592.jpg); actions: ArrowDown+ArrowLeft ×6, ArrowLeft ×2, Space ×4, ArrowLeft+Space ×2, ArrowUp ×2, idle ×3, ArrowUp+Space ×2, ArrowRight ×2, ArrowDown ×2, ArrowDown+ArrowRight ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 44.0–45.0s (1.0s):** No-input interval occurs during active play. The adjacent screenshots show changing player/indicator state, so this is not a static lifecycle screen; whether the gap was intentional is unknown.
  - Screenshots: [43.0s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000860.jpg), [46.8s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000936.jpg); actions: ArrowDown+ArrowRight ×2, Space ×4, ArrowRight+Space ×2, ArrowLeft+Space ×2, idle ×5, ArrowUp ×2, ArrowDown+Space ×2, ArrowLeft ×2, ArrowDown ×2, ArrowRight ×2, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 52.6–53.8s (1.2s):** No-input interval during active play; adjacent samples show active-state changes. It may be intentional, but the trace does not establish intent.
  - Screenshots: [51.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001028.jpg), [56.2s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001124.jpg); actions: ArrowRight ×2, Space ×2, idle ×3, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2, ArrowLeft+Space ×4, ArrowRight+Space ×4, ArrowDown+ArrowLeft ×2, ArrowUp+Space ×4, ArrowDown+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 64.2–65.6s (1.4s):** No-input interval lies within active gameplay, bounded by active screenshots with player-state/indicator changes. Intentional waiting remains possible.
  - Screenshots: [64.6s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001292.jpg), [69.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001388.jpg), [60.2s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001204.jpg); actions: Space ×4, ArrowUp+Space, ArrowDown+Space ×6, ArrowRight+Space ×6, ArrowLeft+Space ×2, idle ×4, ArrowDown+ArrowLeft ×2, ArrowRight ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 73.4–74.4s (1.0s):** No-input interval between active-play samples. Player/indicator state changes across the surrounding screenshots, but there is no direct evidence about intent.
  - Screenshots: [74.2s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001484.jpg), [69.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001388.jpg), [78.4s](../episodes/v2038-20261220_100239-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001568.jpg); actions: ArrowDown+Space ×3, ArrowRight+Space ×4, Space ×5, idle ×5, ArrowLeft+ArrowUp ×2, ArrowRight ×2, ArrowDown ×2, ArrowLeft ×2, ArrowDown+ArrowLeft ×2.
  - Cause (unknown): not established.

### Visual summary

The trace shows repeated short runs separated by title/restart screens. Gameplay often changes score/indicator, player position, or lifecycle, so repeated-action candidates are not treated as having no visible result. Several short no-input intervals are bounded by active gameplay and could be intentional waits. Deterministic metrics: strategic LLM 9/9 responses, no failures or timeouts, mean latency 2.7864995798898033 s, p95 3.024634136003442 s, max 3.024634136003442 s; script validation/execution failure counts are zero. Many requested key signatures have missing-key discrepancies, but each listed discrepancy reports actual_input_confirmed=true; requested keys therefore cannot be assumed fully delivered, and no discrepancy is treated as a confirmed gameplay cause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: cited screenshots do not overlap the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2129386349697597s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0117237989907153s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.812470015953295s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412355792999733s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.21305963100167s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011239855957683s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815508387982845s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.411453947948758s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.21453836094588s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.01567738497397s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.814141531998757s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.617268215981312s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.216224879957736s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.211372308956925s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 18.012024359952193s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 20.01276383799268s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.816724107949995s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.622128007991705s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.420192417979706s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.611399465997238s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 25.41279647895135s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.211463550978806s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.011001035978552s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.21536282694433s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 28.21110116795171s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.01134311198257s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 29.812108508951496s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 30.615546443965286s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.417248043988366s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 32.41528599295998s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.41192054498242s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.21151734999148s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 37.01154865894932s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 37.81093320995569s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 38.61123855097685s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 39.41463932598708s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 41.21257497696206s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.01414063596167s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 43.61041710199788s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 45.01115331298206s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 46.61088462395128s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 47.41154525097227s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 48.21118847397156s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 49.81123765697703s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.613777987950016s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.41781288495986s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 52.21585623297142s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 53.81043332698755s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.613140681991354s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 56.41041714599123s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 57.210187586955726s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 57.80963585397694s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 58.60997014096938s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 59.41345099796308s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 61.21448602696182s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 62.01334569696337s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 62.61213235196192s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 63.209902285947464s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 65.61089020699728s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 66.4096189699485s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 68.61012702598237s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 69.41002295498038s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 70.21091624599649s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 72.21315588295693s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.00980381097179s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 74.40948004298843s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.00952884496655s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.80937913199887s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 77.6098912099842s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 80.01046787097584s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 80.81390998698771s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 81.61194099497516s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 82.412944916985s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 82.61301015299978s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 83.609096517961s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 84.80846540798666s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 85.40872753795702s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.21123541594716s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 88.00828101596562s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.81035826995503s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.40903361298842s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.21206149895443s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.41716445499333s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 91.41354744497221s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 92.21185523096938s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 93.00823489198228s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.00867456599372s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 96.80793354799971s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.40960489498684s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 98.20837938395562s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
