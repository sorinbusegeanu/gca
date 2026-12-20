# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2044-20261220_113459-gcastarter_r01_01_asteroid_capitalist

Duration: 100.89s; visual review: `complete`.

### Trace metrics

Strategic LLM: 13 requests; 13 responses; latency mean/p95/max = 6.376875809317705/10.977191408048384/10.977191408048384 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=2; execution failures=0; confirmed requested/executed discrepancies=66.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~6.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~22.7s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~72.0s, death_or_restart ~22.7s, start_screen ~6.0s.
- **Trace candidates for visual confirmation:** 3 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 6.376875809317705; p95 10.977191408048384; max 10.977191408048384 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 2; execution 0; input discrepancies 66.

### Detected problems

- **start_screen 0.2–6.2s (6.0s):** Title screen preceded gameplay; a click was issued, and gameplay was active by the next available sample.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.2s](../episodes/v2044-20261220_113459-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000124.jpg); actions: left mouse ×2, idle, a + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 78.2–100.9s (22.7s):** The game transitions from active play to a result/title screen showing congratulations and $510. It is completion, not evidence of death; use this category because the schema has no completion state.
  - Screenshots: [78.2s](../episodes/v2044-20261220_113459-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001564.jpg), [82.2s](../episodes/v2044-20261220_113459-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001644.jpg), [85.8s](../episodes/v2044-20261220_113459-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001716.jpg); actions: left mouse ×5.
  - Cause (unknown): not established.

### Visual summary

Gameplay ran from the initial title screen into active play, scoring $510 before transitioning to a congratulations/result title screen. Scores increased repeatedly, so the long repeated-fire periods cannot be broadly labeled ineffective. Several score-flat sample intervals are present, but causes are not directly established. Deterministic metrics: 13/13 strategic requests returned; mean latency 6.376875809317705 s, p95/max 10.977191408048384 s; 2 validation failures rejected aim-farright-fire and aim-upright-fire; 0 execution failures. The trace reports 250 confirmed input observations and many requested-versus-observed discrepancies, but physical input was still confirmed for those listed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 31.5 words across 13 response(s).
- **Useful discoveries:** Response 59c536267176463bb347eaedabcb7ae8 correctly connects $20 score growth to successful kills and notes player/enemy relative locations. Response 5733915110634104aac7462c037b9f42 correctly records score progression to $110 and later response 1f3a16d5fe7947f9bd93ac0727ca4c10 records $260. The supplied screenshots support repeated score progression and the game’s displayed controls: WASD/arrow keys to move, mouse to aim and shoot.
- **Redundant or stale information:** Several findings repeatedly say aim scripts miss or recommend the same old actions while score continues to increase. Once the screen changed to congratulations/$510 at response 561332e1ff8f4018819317979985a44b, aim-performance findings and enemy-position targeting advice were stale. Subsequent recommendations to continue firing or restart were not supported as useful by the supplied result-screen samples.
- **Incorrect observations:** Response 561332e1ff8f4018819317979985a44b states the player died and returned to a menu. The reviewed screenshots instead show a congratulations screen with $510 at gga-1:asteroid_capitalist:1564 and thereafter; they do not show death. Response 4e59ceb464d54fd6a085e021efcb1767 asserts aim positions missed, but the requested screenshots cited in its context are not all among the reviewed screenshots, so that claim cannot be independently visually verified here. Response 59c536267176463bb347eaedabcb7ae8 says scripts successfully fire and move right, but the supplied action signatures include many inputs where requested keys/buttons were missing; physical input is confirmed, yet requested signatures were not fully realized.
- **Useful knowledge retained across calls:** The score-to-kill relationship and basic control facts were retained across responses, and score observations advanced from $20 to $260, $400, and $510. However, memory did not reliably retain the lifecycle distinction: the later responses repeat the unsupported death/menu interpretation rather than correcting it from the available result screen. Execution discrepancy metrics were not integrated into the claims that actions successfully performed the intended movement/fire signature.
- **Recommended improvements:** Require each strategic finding to distinguish observed screenshot facts from inferred causes and to cite only screenshots actually reviewed. Before asserting death, menu, or aim failure, verify lifecycle/score evidence; represent congratulations/result as completion rather than death. Summarize exact requested-versus-confirmed physical input discrepancies before claiming a script executed as requested. Retire or explicitly timestamp stale enemy-position and aim recommendations after the result screen. Preserve deterministic latency and discrepancy counts exactly; do not infer causal failure from a flat score alone.

### LLM-generated scripts

Proposed: 53; registered: 51; rejected: 2.
- `aim-right-fire`: left at (0.75, 0.30) for 200ms; selected by the CPU 10 time(s).
- `aim-up-fire`: left at (0.50, 0.15) for 200ms; selected by the CPU 9 time(s).
- `aim-upright-fire`: left at (0.70, 0.20) for 200ms; selected by the CPU 9 time(s).
- `move-right-aim-right-fire`: d for 150ms; left at (0.75, 0.30) for 200ms; selected by the CPU 10 time(s).
- `move-up-aim-upright-fire`: w for 150ms; left at (0.70, 0.20) for 200ms; selected by the CPU 10 time(s).
- `move-right-aim-upright-fire`: d for 150ms; left at (0.70, 0.20) for 200ms; selected by the CPU 11 time(s).
- `move-up-aim-right-fire`: w for 150ms; left at (0.75, 0.30) for 200ms; selected by the CPU 10 time(s).
- `aim-right-hold-fire`: left at (0.75, 0.30) for 500ms; selected by the CPU 5 time(s).
- `aim-upright-hold-fire`: left at (0.70, 0.20) for 500ms; selected by the CPU 16 time(s).
- `move-right-up-aim-right-fire`: w+d for 200ms; left at (0.75, 0.30) for 200ms; selected by the CPU 7 time(s).
- `move-right-up-aim-upright-fire`: w+d for 200ms; left at (0.70, 0.20) for 200ms; selected by the CPU 0 time(s).
- `aim-right-sweep-fire`: left at (0.75, 0.30) for 200ms; left at (0.75, 0.15) for 200ms; selected by the CPU 0 time(s).
- `aim-upright-sweep-fire`: left at (0.70, 0.20) for 200ms; left at (0.85, 0.15) for 200ms; selected by the CPU 0 time(s).
- `aim-farright-fire`: left at (0.90, 0.25) for 200ms; selected by the CPU 3 time(s).
- `aim-farright-hold-fire`: left at (0.90, 0.25) for 500ms; selected by the CPU 22 time(s).
- `move-right-aim-farright-fire`: d for 150ms; left at (0.90, 0.25) for 200ms; selected by the CPU 18 time(s).
- `aim-farright-low-fire`: left at (0.90, 0.75) for 200ms; selected by the CPU 0 time(s).
- `aim-farright-low-hold-fire`: left at (0.90, 0.75) for 500ms; selected by the CPU 0 time(s).
- `move-right-aim-farright-low-fire`: d for 150ms; left at (0.90, 0.75) for 200ms; selected by the CPU 0 time(s).
- `aim-up-farright-fire`: left at (0.85, 0.15) for 200ms; selected by the CPU 0 time(s).
- `aim-up-farright-hold-fire`: left at (0.85, 0.15) for 500ms; selected by the CPU 0 time(s).
- `move-right-aim-up-farright-fire`: d for 150ms; left at (0.85, 0.15) for 200ms; selected by the CPU 0 time(s).
- `aim-farright-mid-fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 0 time(s).
- `move-up-aim-farright-fire`: w for 150ms; left at (0.90, 0.25) for 200ms; selected by the CPU 5 time(s).
- `move-up-aim-farright-hold-fire`: w for 150ms; left at (0.90, 0.25) for 500ms; selected by the CPU 14 time(s).
- `move-right-up-aim-farright-fire`: w+d for 200ms; left at (0.90, 0.25) for 200ms; selected by the CPU 0 time(s).
- `move-right-up-aim-farright-hold-fire`: w+d for 200ms; left at (0.90, 0.25) for 500ms; selected by the CPU 0 time(s).
- `aim-center-top-fire`: left at (0.50, 0.10) for 200ms; selected by the CPU 7 time(s).
- `aim-center-top-hold-fire`: left at (0.50, 0.10) for 500ms; selected by the CPU 0 time(s).
- `move-up-aim-center-top-fire`: w for 150ms; left at (0.50, 0.10) for 200ms; selected by the CPU 0 time(s).
- `aim-farright-hold-fire-long`: left at (0.90, 0.25) for 1000ms; selected by the CPU 22 time(s).
- `move-right-aim-farright-hold-fire-long`: d for 200ms; left at (0.90, 0.25) for 1000ms; selected by the CPU 40 time(s).
- `aim-center-hold-fire-long`: left at (0.50, 0.25) for 1000ms; selected by the CPU 11 time(s).
- `move-right-aim-center-hold-fire-long`: d for 200ms; left at (0.50, 0.25) for 1000ms; selected by the CPU 14 time(s).
- `aim-upright-hold-fire-long`: left at (0.70, 0.20) for 1000ms; selected by the CPU 0 time(s).
- `move-up-aim-farright-hold-fire-long`: w for 200ms; left at (0.90, 0.25) for 1000ms; selected by the CPU 0 time(s).
- `aim-center-top-hold-fire-long`: left at (0.50, 0.10) for 1000ms; selected by the CPU 0 time(s).
- `move-right-aim-center-top-hold-fire-long`: d for 200ms; left at (0.50, 0.10) for 1000ms; selected by the CPU 0 time(s).
- `move-right-aim-diagonal-chain-fire`: d for 200ms; left at (0.75, 0.30) for 1000ms; selected by the CPU 0 time(s).
- `move-right-aim-diagonal-chain-fire-long`: d for 300ms; left at (0.80, 0.25) for 1500ms; selected by the CPU 0 time(s).
- `move-up-aim-diagonal-chain-fire`: w for 200ms; left at (0.75, 0.30) for 1000ms; selected by the CPU 0 time(s).
- `aim-diagonal-chain-fire`: left at (0.75, 0.30) for 1000ms; selected by the CPU 0 time(s).
- `aim-diagonal-chain-fire-long`: left at (0.80, 0.25) for 1500ms; selected by the CPU 0 time(s).
- `move-right-aim-diagonal-chain-fire-sweep`: d for 200ms; left at (0.75, 0.30) for 500ms; left at (0.85, 0.20) for 500ms; selected by the CPU 0 time(s).
- `aim-diagonal-chain-fire-sweep`: left at (0.75, 0.30) for 500ms; left at (0.85, 0.20) for 500ms; selected by the CPU 0 time(s).
- `move-right-aim-diagonal-chain-fire-sweep-long`: d for 300ms; left at (0.75, 0.30) for 750ms; left at (0.85, 0.20) for 750ms; selected by the CPU 0 time(s).
- `aim-diagonal-chain-fire-sweep-long`: left at (0.75, 0.30) for 750ms; left at (0.85, 0.20) for 750ms; selected by the CPU 0 time(s).
- `move-up-aim-diagonal-chain-fire-sweep`: w for 200ms; left at (0.75, 0.30) for 500ms; left at (0.85, 0.20) for 500ms; selected by the CPU 0 time(s).
- `move-left-aim-farright-hold-fire`: a for 200ms; left at (0.90, 0.50) for 1000ms; selected by the CPU 14 time(s).
- `move-up-aim-center-hold-fire`: w for 200ms; left at (0.50, 0.50) for 1000ms; selected by the CPU 14 time(s).
- `move-right-aim-farright-hold-fire`: d for 200ms; left at (0.90, 0.50) for 1000ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.6325960340327583s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.8341483930125833s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.633126827015076s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.2376042869873345s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.030688085011207s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.837298698024824s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.630590968998149s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.633783272001892s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.841528666031081s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.64731876598671s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.467506562999915s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.69133594701998s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.267810559016652s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 16.260835072025657s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 17.059139680000953s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.871828820032533s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 19.10765524598537s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 20.34249525598716s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 23.17894921003608s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 23.7776668620063s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 24.81658524402883s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 25.4413868120173s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 26.0681138500222s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 26.876287583028898s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 27.470332862983923s: missing keys ['ArrowRight', 'w'], missing buttons [], wheel mismatch=False.
- At 29.12541576300282s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 30.36179620499024s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 31.589211693033576s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 32.403546196990646s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 33.59223013400333s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 34.191968633036595s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 34.81461128400406s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.420271403039806s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.43117280700244s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.454084641998634s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.46158358902903s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 39.479850247036666s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 43.459608531033155s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.05890895699849s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.69892851501936s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 45.28689839004073s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.32359995500883s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.308587348030414s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.92228131002048s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 50.49146632902557s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 52.70426992798457s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.7113859130186s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 54.716382974991575s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 58.90460528101539s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.75970743002836s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 65.38588293700013s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 66.19432650599629s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.00641208299203s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 68.43888765602605s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.67487132601673s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 70.2649642060278s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 72.85041225102032s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.47641941101756s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 75.69265785702737s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 78.52564328198787s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 80.74150479701348s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.92933317698771s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 86.13713902799645s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.32699191203574s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 94.72414422401926s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 97.9263163980213s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2044-20261220_113459-gcastarter_r01_02_off_line

Duration: 100.23s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.5649448328690294/2.850266441004351/2.850266441004351 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=95.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~21.0s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~4.4s across 5 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~74.8s, death_or_restart ~21.0s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 7 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 2.5649448328690294; p95 2.850266441004351; max 2.850266441004351 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 95.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** The observed initial title screen requires Space to start; Space was physically confirmed at the initial sample, followed by active gameplay by 4.4s.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): Initial title screen before gameplay; Space input was confirmed..
- **death_or_restart 13.6–26.4s (12.8s):** Repeated title/restart screens between runs. Scores changed across the sampled restart screens, so this is not a no-result action period. Inputs included some confirmed Space presses, but intervening no-input and action groups make the exact restart timing unclear.
  - Screenshots: [13.6s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000272.jpg), [17.8s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000356.jpg), [21.8s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000436.jpg); actions: Space, idle ×2, ArrowUp, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 65.4–69.2s (3.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [65.4s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001308.jpg), [69.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001384.jpg); actions: idle ×2, ArrowRight+Space ×2, Space.
  - Cause (unknown): not established.
- **death_or_restart 86.2–90.6s (4.4s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [86.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001724.jpg), [90.6s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001812.jpg); actions: idle, ArrowDown+ArrowRight ×2, ArrowRight+Space, ArrowRight+ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.4–5.4s (1.0s):** Trace flags an input-free interval needing visual review. Adjacent samples show active gameplay at 0.2 and 4.4s; score advances from 5 to 11 by 5.2s. This may be intentional waiting to accrue score on the line, rather than ineffective play.
  - Screenshots: [4.4s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg), [9.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000184.jpg), [0.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 26.4–26.6s (0.2s):** Flagged no-input interval; the sampled endpoint at 26.4s is active gameplay, but score remains 0 across nearby samples through 26.2s. A later score increase and player-state change follows; waiting versus lack of useful steering is unclear.
  - Screenshots: [26.4s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000528.jpg), [30.8s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000616.jpg), [21.8s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000436.jpg); actions: ArrowRight+Space ×2, idle ×6, ArrowLeft+ArrowUp ×2, ArrowRight ×2, ArrowLeft+Space ×4, ArrowDown+ArrowRight ×2, ArrowUp, Space, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 31.4–32.4s (1.0s):** Flagged no-input interval in an active run: score is 9 at 30.8s and remains 9 at 32.2s, before dropping to 1 at 33.2s. This may be intentional waiting, but the trace cannot establish intent.
  - Screenshots: [30.8s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000616.jpg), [35.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000704.jpg), [26.4s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000528.jpg); actions: ArrowDown+ArrowRight, ArrowUp ×2, Space ×4, idle ×6, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft ×2, ArrowLeft+Space ×2, ArrowDown, ArrowDown+Space ×2, ArrowRight ×2, ArrowRight+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 44.0–45.2s (1.2s):** Trace flags no input; active-gameplay scores rise from 1 at 43.2s to 12 at 45.2s. With this game's score earned by staying on the line, intentional waiting is plausible, not demonstrably ineffective.
  - Screenshots: [43.6s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000872.jpg), [48.0s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000960.jpg), [39.0s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000780.jpg); actions: ArrowUp+Space, ArrowLeft+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft ×2, ArrowDown+ArrowRight ×2, ArrowDown, Space ×2, idle ×5, ArrowRight ×2, ArrowLeft+Space ×2, ArrowUp ×8.
  - Cause (likely): not established.
- **no_input_active_gameplay 48.6–49.6s (1.0s):** Input-free interval overlaps an active run whose score rises from 24 at 48.2s to 30 at 49.2s. Staying on the line can accrue score, so this is likely intentional waiting rather than an ineffective interval.
  - Screenshots: [48.0s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000960.jpg), [52.2s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001044.jpg), [43.6s](../episodes/v2044-20261220_113459-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000872.jpg); actions: ArrowDown+ArrowRight, idle ×5, ArrowRight ×2, ArrowLeft+Space ×4, ArrowUp ×9, Space, ArrowLeft+ArrowUp ×2, ArrowLeft ×2, ArrowDown+Space ×2, ArrowDown.
  - Cause (likely): not established.

### Visual summary

The episode repeatedly enters gameplay, accumulates score, and returns to restart screens. Scores and player/lifecycle state change across the sampled intervals, including during repeated action signatures; there is no visually supported stretch of repeated actions with no result. The initial title screen and later restart screens are distinct. No-input gaps are short and may represent intentional waiting on the line, which is a scoring strategy here. The deterministic trace reports 15 strategic requests and responses, no failures, mean latency 2.5649448328690294s, p95 2.850266441004351s, max 2.850266441004351s; 224 confirmed input observations; and many requested-vs-executed discrepancies with missing keys despite actual input confirmation. These metrics are reported as supplied, not estimated.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 38.5 words across 15 response(s).
- **Useful discoveries:** Response dc82035fd0fc46ef87e7df4f3fc78e59 correctly identified score as time on the green line, vertical movement, orange hazards, blue healing, and Space restart; later responses retained the core mechanic. Response 77ded591e87b423b9942b2358f6d0b69 added that the line turns purple and player death follows health depletion, consistent with reviewed gameplay/restart evidence.
- **Redundant or stale information:** The same core gameplay instructions and restart advice were repeated in nearly every response. Later statements such as the current run score being 9, 10, or 20 became stale as runs restarted and changed; they should be scoped to the observation time rather than carried forward as current state.
- **Incorrect observations:** Some response request IDs include screenshots not in reviewed_screenshot_ids, so claims about those screenshots cannot be treated as visually verified. The submitted action history reports requested/executed discrepancies but actual input confirmation remains true; these should not be described as failed executions. The findings sometimes report score as a current run result despite later score reset/restart evidence.
- **Useful knowledge retained across calls:** The main game rules were retained from dc82035fd0fc46ef87e7df4f3fc78e59 through later responses, including 77ded591e87b423b9942b2358f6d0b69 and 56eeffa4fa314f5b86ec04311c8cf427. The later response correctly preserved the green-line scoring and health/hazard interpretation while updating the reported current-run score, though that score was subsequently stale.
- **Recommended improvements:** Keep a compact, evidence-tagged mechanic note (score condition, steering axis, hazards, healing, restart) and maintain run state separately with timestamp and screenshot provenance. When prior findings are passed forward, explicitly mark them as historical and revalidate score/lifecycle against only reviewed screenshots. Compare requested signatures with confirmed physical feedback rather than inferring failure from missing_keys alone. Avoid repeatedly restating unchanged mechanics and distinguish screenshots included in requests from those actually reviewed.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2123475999687798s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0135327790048905s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8131469969521277s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.413907968963031s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.211291566956788s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.012563806958497s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815199857985135s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.41155959997559s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.21366130397655s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.015062988968566s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.814770663972013s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.616442053986248s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.215496752993204s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.012549987004604s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.817043047980405s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.210512704972643s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.01421042898437s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 23.014808076957706s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.81397078599548s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.61066436796682s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.611263954953756s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.416482684959192s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 30.213895739987493s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.009886863001157s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 32.41341616900172s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 34.612664869986475s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.41580311296275s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 36.21443700796226s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 37.01349748595385s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.610245880961884s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 39.210613386007026s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 40.012205384962726s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 40.81532090296969s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 41.618300431000534s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 42.41541940899333s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 45.210006745997816s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.01103814598173s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 46.61576702399179s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.413338284997735s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.21656695497222s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.61598212597892s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.60966616298538s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.41647416196065s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 53.21362187899649s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 53.81313833396416s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.80964716698509s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.610190086008515s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 57.41036198299844s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 58.21278026496293s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.21306048397673s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 60.80937264900422s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.60912721598288s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 62.40944096399471s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.20914426096715s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 64.01029245997779s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 64.61282008199487s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 66.61055558099179s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 67.20977089297958s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.8092782239546s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 68.0123847599607s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 69.60886847600341s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 70.21014946099604s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 71.01126730896067s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.81122380297165s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.61005408095662s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.20984707796015s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.00904891896062s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.6117453739862s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 74.81361844495405s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.41493126098067s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 77.21203807997517s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.01144394197036s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 78.80848156899447s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 79.60843928396935s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 80.21358582400717s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 82.21030470798723s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 83.01202094595646s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 83.81152555195149s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 84.6077148669865s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 85.20771606895141s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.4115868479712s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.008305181982s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.80879288900178s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.61076626600698s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 89.41315343300812s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.21490361000178s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.80879616795573s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.60748666600557s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 92.40767966397107s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 94.41576375899604s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.21080867899582s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.20742334600072s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.8076462369645s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.60901859396836s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 99.40747227397515s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2044-20261220_113459-gcastarter_r02_01_asteroid_capitalist

Duration: 100.85s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 4.765051315336799/8.337648154003546/8.337648154003546 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=80.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~14.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~80.2s, death_or_restart ~14.6s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 4 input-free; 12 repeated-action windows.
- **Strategic LLM latency:** mean 4.765051315336799; p95 8.337648154003546; max 8.337648154003546 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 80.

### Detected problems

- **start_screen 0.2–6.0s (5.8s):** Initial title/instructions and Play screen observed before active gameplay; the initial screen is followed by active play by 6.0s.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.0s](../episodes/v2044-20261220_113459-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000120.jpg); actions: left mouse ×2, idle, a + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 86.2–100.8s (14.6s):** The game reached the $700 congratulations/Play screen by 82.8s and stayed there through the final sample; subsequent sustained firing/movement attempts did not restart gameplay. This is a post-game lifecycle screen, not active input-free gameplay.
  - Screenshots: [86.2s](../episodes/v2044-20261220_113459-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001724.jpg), [90.0s](../episodes/v2044-20261220_113459-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001800.jpg), [95.4s](../episodes/v2044-20261220_113459-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001908.jpg); actions: left mouse ×5.
  - Cause (confirmed): Gameplay ended at the $700 congratulations screen; no Play-click restart is evidenced in the supplied actions..

### Visual summary

Gameplay became active after the initial title screen and score rose steadily to $700. The evaluation ended on the post-run congratulations screen, which persisted through the final screenshot despite further actions. Deterministic metrics report 15 strategic LLM requests/responses, 15 findings, average 34.8 words, and latency mean 4.765051315336799s, p95 8.337648154003546s, max 8.337648154003546s. No validation or execution failures; requested-vs-observed discrepancies were reported with actual input confirmed, so they do not establish missing physical input. Requested signatures often include left mouse, while confirmed held-button feedback shows left during the supplied reviewed intervals; no discrepancy here proves the mouse action caused or failed to cause score changes.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 34.8 words across 15 response(s).
- **Useful discoveries:** Response 2c18688e52d04982a2ca27c44e2babb9 correctly recognized the initial title screen had become live play and noted score 0 to 20; later evidence confirms score continued to rise. Response 29e946ba4f934dfe809f8b6599f42fcd correctly recognized the $700 congratulations/Play screen as game-over, supported by reviewed screenshot gga-1:asteroid_capitalist:1724.
- **Redundant or stale information:** Many later findings repeat that the ship is upper-left and that aiming/moving right is needed (for example 80a45a58d79848fb8c6303725dd6d6ba and 0a9e5447b4c94dfb8ac8d2eab1f0b9e1). They add little once score is steadily increasing. The recommendation to continue gameplay at the post-run screen is stale unless a Play click is actually executed.
- **Incorrect observations:** Response a48881e31afe4d96868b5260764a42c5 states score remains $20 while also asserting successful repositioning; at the next reviewed sample gga-1:asteroid_capitalist:424 score is $80, so that memory was already stale by response time. Response 29e946ba4f934dfe809f8b6599f42fcd calls the screen a player death, but the reviewed image explicitly says congratulations and $700; completion/end screen is supported, while a death cause is not. Response 80a45a58d79848fb8c6303725dd6d6ba calls aiming/movement effective based partly on score growth, but the supplied screenshots do not isolate which input caused each score increase.
- **Useful knowledge retained across calls:** The later responses retained the broad high-level progression to $700 and correctly identified a post-run screen in response 29e946ba4f934dfe809f8b6599f42fcd. However, the subsequent submitted action history still contained repeated aim/fire/movement scripts rather than a confirmed Play click, and the state remained unchanged in reviewed screenshots 1800, 1908, and 1996.
- **Recommended improvements:** Keep timestamped score/state evidence separate from causal claims. Require response findings to cite only reviewed screenshot IDs; several request screenshot IDs are outside reviewed_screenshot_ids and cannot be treated as visually verified here. At the end screen, classify completion/restart state, avoid inferring death, and recommend/execute a Play click only after confirming a restart action. Prune repeated positional advice when score is advancing; use the deterministic 15 findings and 34.8-word mean as supplied, and preserve exact latency metrics rather than approximating.

### LLM-generated scripts

Proposed: 21; registered: 21; rejected: 0.
- `aim-center-fire`: left at (0.50, 0.40) for 200ms; selected by the CPU 3 time(s).
- `aim-right-fire`: left at (0.75, 0.40) for 200ms; selected by the CPU 18 time(s).
- `aim-up-fire`: left at (0.50, 0.20) for 200ms; selected by the CPU 3 time(s).
- `move-right-fire`: d+left at (0.50, 0.40) for 200ms; selected by the CPU 3 time(s).
- `move-up-fire`: w+left at (0.50, 0.40) for 200ms; selected by the CPU 3 time(s).
- `move-diagonal-fire`: w+d+left at (0.50, 0.40) for 200ms; selected by the CPU 18 time(s).
- `aim-upright-fire`: left at (0.80, 0.20) for 200ms; selected by the CPU 6 time(s).
- `move-right-up-fire`: w+d+left at (0.80, 0.30) for 200ms; selected by the CPU 6 time(s).
- `move-right-aim-right-fire`: d+left at (0.75, 0.40) for 200ms; selected by the CPU 3 time(s).
- `move-up-aim-right-fire`: w+left at (0.75, 0.40) for 200ms; selected by the CPU 3 time(s).
- `aim-center-sustain`: left at (0.50, 0.50) for 1000ms; selected by the CPU 66 time(s).
- `aim-right-sustain`: left at (0.75, 0.40) for 1000ms; selected by the CPU 0 time(s).
- `aim-upright-sustain`: left at (0.80, 0.20) for 1000ms; selected by the CPU 0 time(s).
- `move-right-aim-center-sustain`: d+left at (0.50, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `move-up-aim-right-sustain`: w+left at (0.75, 0.40) for 1000ms; selected by the CPU 77 time(s).
- `move-diagonal-aim-right-sustain`: w+d+left at (0.75, 0.40) for 1000ms; selected by the CPU 0 time(s).
- `move-up-aim-center-sustain`: w+left at (0.50, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `move-right-aim-right-sustain`: d+left at (0.75, 0.40) for 1000ms; selected by the CPU 0 time(s).
- `move-diagonal-aim-center-sustain`: w+d+left at (0.50, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `move-up-aim-upright-sustain`: w+left at (0.80, 0.20) for 1000ms; selected by the CPU 0 time(s).
- `aim-far-right-fire`: left at (0.88, 0.40) for 1000ms; selected by the CPU 40 time(s).

### Requested versus executed inputs

- At 1.632466403010767s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.8343873400008306s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.634816712001339s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.241471323010046s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.041464918002021s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.841470520012081s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.640923710016068s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.629584757029079s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.842601648997515s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.649765382986516s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.463108887022827s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.679147463990375s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.257131950987969s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 16.246030914015137s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 17.046501117001753s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.86388097901363s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 19.08104340103455s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 20.305988774984144s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.5074012640398s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 22.49737483501667s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 24.342456771992147s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 25.159723623015452s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 26.411608098016586s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 27.225040949997492s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 28.875717349990737s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 30.0459089030046s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 30.648952044022735s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 31.298579923983198s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 31.908010446000844s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 32.51957850798499s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 33.14886768901488s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 33.74465564702405s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 34.342747114016674s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 35.315790779015515s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 35.92510382301407s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.55701520299772s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 37.15984474302968s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.77367226901697s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 38.591405272018164s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 39.38714558101492s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 39.97510365600465s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 40.96724386699498s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 41.562063463032246s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.200328544015065s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 42.81965295202099s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 43.41123808902921s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 44.23139050300233s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 45.041143400012515s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 46.275080652034376s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 47.49328426003922s: missing keys ['ArrowLeft', 'w'], missing buttons [], wheel mismatch=False.
- At 48.29190451500472s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.47863159299595s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 50.08204264403321s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 50.701895067992155s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 51.306366291013546s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.52362600201741s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 56.10070629802067s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 56.72052833402995s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 57.353678121988196s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 58.140116384020075s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.
- At 60.72452529298607s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.338375955005176s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 61.9571578160394s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 62.75441321101971s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 65.34499865001999s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 67.56054396199761s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 68.36920364398975s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 69.16866625199327s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.74768657702953s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 73.98359226901084s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 74.770901218988s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.54256701399572s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 79.76182859600522s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 81.97166808298789s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 84.61836767499335s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 86.8251303830184s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.39564473502105s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 91.61361843702616s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 95.59829170303419s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 97.81461882102303s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.

## off_line — v2044-20261220_113459-gcastarter_r02_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.5752127658692188/2.8896762619842775/2.8896762619842775 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=89.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~34.8s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~60.9s, death_or_restart ~34.8s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 11 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 2.5752127658692188; p95 2.8896762619842775; max 2.8896762619842775 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 89.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Initial title screen displays instructions and prompts Space to start. The first sample already shows active gameplay after the initial Space input.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 13.6–25.8s (12.2s):** Repeated title/restart screens occur between active runs; screenshots show post-game scores rather than a title before gameplay. Inputs include repeated Space and arrow attempts, but no single confirmed cause for individual transitions is established.
  - Screenshots: [13.6s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000272.jpg), [17.8s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000356.jpg), [21.4s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000428.jpg); actions: Space ×2, idle ×2, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 38.0–48.4s (10.4s):** A strong active run reaches score 31, then the next sampled state is a restart screen with score/high score 50; subsequent active/restart states show repeated run resets. Restart screens are lifecycle changes, not menus or input-free gameplay.
  - Screenshots: [38.0s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000760.jpg), [42.6s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000852.jpg), [48.4s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000968.jpg); actions: Space, idle, ArrowLeft+ArrowUp, ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 52.8–61.0s (8.2s):** A strong active run reaches score 31, then the next sampled state is a restart screen with score/high score 50; subsequent active/restart states show repeated run resets. Restart screens are lifecycle changes, not menus or input-free gameplay.
  - Screenshots: [52.8s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001056.jpg), [56.6s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001132.jpg), [61.0s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001220.jpg); actions: idle ×2, ArrowRight ×2, Space.
  - Cause (unknown): not established.
- **death_or_restart 79.2–83.2s (4.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [79.2s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001584.jpg), [83.2s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001664.jpg); actions: idle, ArrowLeft, ArrowLeft+Space, ArrowRight+Space, ArrowDown+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 31.0–32.0s (1.0s):** A no-input interval is reported during active play; adjacent reviewed screenshots show the score and player position unchanged at 2. This may be intentional waiting, and the trace’s no-key calls do not establish that it was an error.
  - Screenshots: [29.4s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000588.jpg), [33.6s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000672.jpg), [25.8s](../episodes/v2044-20261220_113459-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000516.jpg); actions: ArrowLeft, ArrowRight ×2, idle ×7, ArrowRight+Space ×4, ArrowUp, Space ×4, ArrowLeft+ArrowUp ×2, ArrowDown+ArrowRight ×2, ArrowDown, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowLeft+Space ×2.
  - Cause (unknown): not established.

### Visual summary

The episode begins with a title screen, then repeatedly alternates between short active runs and post-run title/restart screens. The strongest visible run reaches score 50/high score 50. Multiple sampled active states show score and player-position changes, so the repeated-action candidates should not generally be characterized as having no visible result. There is one specifically identified active-play no-input interval with unchanged sampled state; intentional waiting remains plausible. Deterministic metrics report 15 strategic requests and 15 responses, zero failures/timeouts/invalid responses, 15 findings, and mean latency 2.5752127658692188 s (p95 2.8896762619842775 s, max 2.8896762619842775 s). The execution discrepancies report requested keys missing while physical input was confirmed; this is distinct from unconfirmed input. For example, at gga-1:off_line:88 the requested ArrowDown+ArrowLeft group is omitted from the displayed key set in the discrepancy list, yet the execution entry confirms physical input and reports observed held keys ArrowDown+ArrowLeft. The supplied screenshots show no explicit menu or pause screen.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 41.1 words across 15 response(s).
- **Useful discoveries:** The game instructions visible in gga-1:off_line:4 establish that score is time spent on the line, staying on the green line preserves health, blue squares increase health, and orange squares drain it quickly. Centered player placement is visible in several active screenshots. The response findings repeatedly retained the core strategy of steering toward the line and avoiding orange hazards (e.g. response_id 9a4a9f34917b4ee3ab4040a2ae190ba2 and cb59418a13f040dea0d6d5ac8b30dfc5).
- **Redundant or stale information:** Responses repeatedly restated the same basic strategy without substantial new observations (e.g. response_id e224b61be12f4c049a639faf8364e890 and d242dda461a84480880219ca28d31074). Repeating that the line turns purple at a particular score became inconsistent: response_id 9a4a9f34917b4ee3ab4040a2ae190ba2 said 17, response_id 86e40cf312df4e1c83e405e0d87aa04e said 50, and response_id 420fbfc72bcd4d5983fc1668e57b7ec5 said 33. The actual screenshots support that the line can be green or purple, but do not establish the precise threshold from all transitions.
- **Incorrect observations:** The strategic claim that the player must stay centered vertically (response_id 86e40cf312df4e1c83e405e0d87aa04e) conflicts with the supplied instruction that the player should stay on the green line and with screenshots showing horizontal offsets from the line (e.g. gga-1:off_line:1400 and gga-1:off_line:1916). The exact purple threshold claims are not reliably supported by the reviewed screenshots. Also, the submitted execution histories frequently mark strategic-script physical execution false while the available action trace separately confirms physical input for some execution IDs; these evidence types should not be conflated.
- **Useful knowledge retained across calls:** The core line-following and hazard guidance persisted across later responses, including response_id 2424d345413046048d9fe0ff6619a564 and response_id 420fbfc72bcd4d5983fc1668e57b7ec5. Later responses also retained that Space restarts after death. However, retention did not prevent contradictory purple-threshold claims or the vertical-centering error.
- **Recommended improvements:** Require each finding to distinguish directly visible facts from inferred mechanics, and to cite only request screenshots actually included in reviewed_screenshot_ids. Maintain a compact, confidence-tagged memory: confirmed controls/objectives, observed player coordinates/line state, and unverified thresholds separately. Before carrying forward thresholds or claims such as vertical centering, compare against current reviewed frames and the game’s literal instructions. For action efficacy, compare repeated signatures with adjacent score/objective/player/lifecycle changes and report requested-versus-confirmed physical input discrepancies exactly rather than inferring missing execution.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2131266639917158s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0130520809907466s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.811529555998277s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.411210980964825s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.2102524359943345s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.010632593010087s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.813129324000329s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.41124415298691s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.212277535989415s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.015521830006037s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.813553328975104s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.61467326496495s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.21510082099121s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.01195637800265s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.81435846199747s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.609113253012765s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 20.209749780013226s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.81072349101305s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.013140811992344s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.413644745014608s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.214635727985296s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 26.20965462800814s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 26.81001962197479s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.0112032960169s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 28.214967931970023s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.813712341012433s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 30.608661413018126s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.009292167960666s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 34.009800800005905s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 34.81351210101275s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 35.612697425996885s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 36.41096969001228s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 37.814605854975525s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 39.81036311399657s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 40.61140394496033s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 41.41365991800558s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.21316455298802s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.41292050201446s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.80855384201277s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.60867958399467s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 47.81307046097936s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.60839655896416s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.00953512999695s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 50.80964283598587s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.608487343997695s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 53.61290625098627s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.40959972300334s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.607468405971304s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.21131816896377s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 58.20884006598499s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 59.01134624599945s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 61.808445139962714s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.21430882799905s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 65.21113214996876s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.0118367819814s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 69.4080093089724s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 70.2098495750106s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 71.01171035098378s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 73.80722369201249s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 74.60798451601295s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.40790239197668s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.20756438997341s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 77.01218630501535s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 77.81061616697116s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.61082520900527s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.60814573196694s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 81.2071739800158s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 81.80856482096715s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 82.61116592196049s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 83.41009118099464s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 84.21064376400318s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 84.41590955096763s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 86.00704633700661s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.60707617696607s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.20728992298245s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.00922206399264s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 88.81055343296612s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.6106635319884s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 90.40948381496128s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.00708543899236s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.60787417297252s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.40688594098901s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 92.61218601797009s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 94.2098204420181s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 95.0121183610172s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.80980827001622s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 96.60784329799935s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.20702761400025s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 99.20656406501075s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2044-20261220_113459-gcastarter_r03_01_asteroid_capitalist

Duration: 100.81s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 4.4119639319367705/5.699879124993458/5.699879124993458 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=21.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~38.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~56.0s, death_or_restart ~38.8s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 4 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 4.4119639319367705; p95 5.699879124993458; max 5.699879124993458 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 21.

### Detected problems

- **start_screen 0.2–6.0s (5.8s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.0s](../episodes/v2044-20261220_113459-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000120.jpg); actions: left mouse ×2, idle, a + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 62.0–100.8s (38.8s):** By this sample the active session has ended; the title/Play screen displays final earnings $640. Later screenshots continue to show this same completed-game screen.
  - Screenshots: [62.0s](../episodes/v2044-20261220_113459-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001240.jpg), [66.0s](../episodes/v2044-20261220_113459-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001320.jpg), [69.4s](../episodes/v2044-20261220_113459-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001388.jpg); actions: left mouse ×5.
  - Cause (confirmed): The game reached its completed-game screen showing $640; later repeated firing/aiming inputs did not restart it..

### Visual summary

The episode began on the title screen, entered active play, and earned $640 before transitioning to a completed-game screen by about 62 s. Gameplay showed substantial score progress; the main ineffective period was repeated aiming/firing after completion, when no restart occurred. Deterministic metrics: 15 findings, average 32.666666666666664 words; strategic latency count 15, mean 4.4119639319367705 s, p95/max 5.699879124993458 s. No strategic calls failed or timed out. Trace reports 218 confirmed input observations; requested/observed discrepancies are listed with actual input confirmed, so they do not alone prove input failure.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution 9b363cb34d674551b31cf14da84bf36b falls outside the problem interval
- repeating_actions_no_visible_result: execution a628c28df4b64c91b199dddf0695cb5d falls outside the problem interval

### Strategic LLM Memory

- **Average findings length:** 32.7 words across 15 response(s).
- **Useful discoveries:** Response ca3ad3422a7c41ec8172eeea3d2bb637 correctly notes mouse aiming/LMB shooting and that movement alone did not aim. Response 9d9eb9607e2c4b6b96da93b5f96e7af3 correctly connects aimed sustained fire with score rising from $20 to $130. Response 3eafd791eee5437bb495d7c1d8575c78 identifies the completed-game screen and that Play is needed to restart before further firing can matter.
- **Redundant or stale information:** Once the completion screen was identified, repeated later findings that the Play button remained visible and firing was ineffective became stale. Response 59421d2e9f56471897c80e72a1d1cbe2 repeats this, and 58f9f36b4ee44434b4c4871b47fb19db and fe049fd04a0340ccb26f1d004863ffc1 continue essentially the same finding despite no restart or score change. Trace shows 103 repeated actions in 64.01 s and another 17 in 9.45 s.
- **Incorrect observations:** Response 3eafd791eee5437bb495d7c1d8575c78 says the player died and returned to menu; reviewed screenshot gga-1:asteroid_capitalist:1240 instead explicitly says “Congratulations, you earned $640,” supporting completed-game/victory rather than death. Responses 1f6d4eb34fbc497a9765af59efb1ec51 and 58f9f36b4ee44434b4c4871b47fb19db say all screenshots confirm game-over, but their listed request screenshot IDs are not all among reviewed screenshots; only the supplied/reviewed samples can be visually confirmed.
- **Useful knowledge retained across calls:** The successful aimed-fire discovery persisted: response 9d9eb9607e2c4b6b96da93b5f96e7af3 recorded $20→$130, and subsequent findings continued reporting score increases through $600. The completion-screen finding from response 3eafd791eee5437bb495d7c1d8575c78 also propagated to later responses, but its death interpretation was retained incorrectly and caused overly repetitive post-completion advice.
- **Recommended improvements:** Separate completion/victory from death based on exact screen text; preserve the distinction in memory. On a verified lifecycle transition, stop treating later identical samples as active gameplay, deduplicate repeated post-completion findings, and recommend one restart click then verify. Require citations to reviewed screenshot IDs only, and do not claim unreviewed request screenshots visually confirm a state. For requested-vs-observed input mismatches, state the discrepancy precisely without asserting failed physical input when actual input is confirmed. Use the supplied deterministic latency and findings metrics verbatim.

### LLM-generated scripts

Proposed: 5; registered: 5; rejected: 0.
- `aim-right-fire-hold`: left at (0.80, 0.40) for 500ms; left at (0.70, 0.30) for 500ms; selected by the CPU 138 time(s).
- `aim-up-fire-hold`: left at (0.60, 0.20) for 500ms; left at (0.50, 0.15) for 500ms; selected by the CPU 155 time(s).
- `aim-center-fire-hold`: left at (0.50, 0.50) for 1000ms; selected by the CPU 0 time(s).
- `aim-diagonal-fire-hold`: left at (0.70, 0.30) for 1000ms; selected by the CPU 0 time(s).
- `aim-low-fire-hold`: left at (0.80, 0.60) for 1000ms; selected by the CPU 36 time(s).

### Requested versus executed inputs

- At 1.617424335971009s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.614680793019943s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.41349220299162s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.026392598985694s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.82128101499984s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.622701207990758s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.420869051013142s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.410978247004095s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.633066727023106s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.417782236007042s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.240308147971518s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.478114105993882s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.297696230991278s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 16.26212667999789s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 16.86044466297608s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 28.343862270005047s: missing keys ['ArrowUp', 'a'], missing buttons [], wheel mismatch=False.
- At 46.62594469200121s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.2580867849756s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.22605522401864s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.25944267399609s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 91.68429379398003s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2044-20261220_113459-gcastarter_r03_02_off_line

Duration: 100.15s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.629572208202444/2.8283059730310924/2.8283059730310924 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=93.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~38.8s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~56.9s, death_or_restart ~38.8s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 8 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 2.629572208202444; p95 2.8283059730310924; max 2.8283059730310924 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 93.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Initial title screen was visible before gameplay; Space was requested and physically confirmed, and gameplay is visible by the next sample.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 13.6–26.8s (13.2s):** Further brief runs repeatedly return to the title/restart screen (e.g. score 12 at 18.8). The sampled screen transitions show starts and deaths interleaved with short gameplay; duration is approximate between samples.
  - Screenshots: [13.6s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000272.jpg), [18.8s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000376.jpg), [22.8s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000456.jpg); actions: Space, idle ×2, ArrowUp, ArrowRight.
  - Cause (confirmed): The displayed score and title/restart state establish completed runs; Space is used for restart..
- **death_or_restart 40.2–53.2s (13.0s):** Additional completed runs and restart screens recur; screenshots show scores 12 and 7, then active gameplay at score 2 after restart.
  - Screenshots: [40.2s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000804.jpg), [44.2s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000884.jpg), [49.0s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000980.jpg); actions: idle ×2, ArrowLeft+Space ×2, Space.
  - Cause (confirmed): The screen explicitly shows the restart prompt and completed-run score..
- **death_or_restart 65.6–78.2s (12.6s):** A score-31 run ends, followed by score-16 and score-5 restart screens before gameplay resumes.
  - Screenshots: [65.6s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001312.jpg), [69.6s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001392.jpg), [73.8s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001476.jpg); actions: Space, idle, ArrowRight, ArrowLeft ×2.
  - Cause (confirmed): The sampled title/restart screens directly show completed runs..
- **no_input_active_gameplay 4.4–5.4s (1.0s):** Trace indicates an input-free interval requiring visual review. Available adjacent samples show score 5 in active gameplay, while subsequent samples show progress (score 11); waiting may be intentional and no gameplay harm is established.
  - Screenshots: [4.4s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000088.jpg), [9.2s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000184.jpg), [0.2s](../episodes/v2044-20261220_113459-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.

### Visual summary

The game was repeatedly started, played briefly, and ended, with multiple death/restart screens. Gameplay often changed score or player placement between samples, so the flagged empty-action candidate is not evidence of repeated actions producing no results. Strategic reporting returned 15 valid findings (average 40.7333 words; mean latency 2.6296 s, p95/max 2.8283 s). The restart/lifecycle interpretation is supported, but some cause claims and individual run descriptions are more specific than the screenshot/action excerpts can establish; requested/executed discrepancies are deterministic and report missing requested keys without implying zero physical input, since actual input was confirmed.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 40.7 words across 15 response(s).
- **Useful discoveries:** The game instructions in the initial screenshot establish that score is time spent on the line, arrow keys move the player, blue squares increase health, and orange squares drain it quickly. The findings repeatedly retained the broad guidance to stay on the line and avoid orange squares. Response 673a87be4bc946e695404eb995f02766 correctly reported score 27/high score 24, but later summaries sometimes confused the current score with a prior run's final score.
- **Redundant or stale information:** Repeatedly restating the same controls and obstacle advice across responses was redundant. The repeated claim that a run had ended at a particular score became stale as soon as another run began; e.g. response 744eb981a48d401fa4a5ea4ca0b5eb82 says the run ended at 16 while the next screenshot 1476 shows a different restart score. The 10 empty chunks were not proof of no progress.
- **Incorrect observations:** Response 0d5d46aa78b64f9db55c8b19aebb6599 asserts score is time on the green line, but screenshot 624 shows the active line purple, and later responses explicitly notice color changes. Response 3c72770362124aa0b31c701c367310ab reports score 20 as current run end despite screenshot 376 showing 12 at 18.8, illustrating stale/misaligned execution-history summaries. Later claims of a single current run score should not be inferred from sparse samples without matching lifecycle evidence.
- **Useful knowledge retained across calls:** The general controls and hazards persisted through later responses, including response 2b3463d3f2904978978de41a44d2f0ea and response 3ece48f58d7447788fcf6455dda489fa, which both preserve the line/obstacle guidance. Later responses also retain that the line can change color, but the score interpretation stays grounded in visible game instructions.
- **Recommended improvements:** Keep a per-attempt state ledger keyed to confirmed start/death transitions; clear current-run score at each restart and avoid carrying prior-run findings forward as present state. Separate directly observed text from inferred mechanics, use ‘line’ rather than ‘green line’ after color changes, and treat blank-input chunks as candidates only when score/objective/player/lifecycle remain unchanged. Compare requested keys with confirmed physical input explicitly: discrepancy entries report missing requested keys even while actual input was confirmed, so do not imply that the entire action failed. Align each claim with reviewed screenshot IDs; unreviewed request IDs in findings are context, not visual evidence.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2136375639820471s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0143130809883587s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8134907779749483s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412810205947608s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.211997690959834s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.012349671975244s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815862966992427s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.412128869968s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.214776615961455s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.018160704988986s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.814481581968721s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.615960529947188s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.21527160500409s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.212924779974855s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.01330540399067s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.81773498695111s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.612306345952675s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 21.211393373960163s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 22.01628222997533s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.014426963985898s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.81206911895424s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 25.41593711497262s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.410915496991947s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 28.21317957196152s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.01430228695972s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 29.8138430849649s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.61162322096061s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.210810574004427s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.81210601294879s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.41513400798431s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.618002924951725s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 36.416284022969194s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.01086988998577s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 37.610694577975664s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 38.41074609296629s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 39.21230273396941s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.21528970496729s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.01384688296821s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 42.81064254697412s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.410821298952214s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 44.014762500999495s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 46.01161666895496s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.61462084797677s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.416105068987235s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.80964492500061s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 51.6116565449629s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 53.61343518196372s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.413656488002744s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.011447347002104s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.61044708499685s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.21074656298151s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 56.810751277953386s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.60978235700168s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 58.210131540952716s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 58.41620224295184s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 60.013422879972495s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 60.81007550196955s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 61.409836897975765s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.01094724598806s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.8095970589784s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.41664634697372s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 65.21810815198114s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.21004581096349s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 68.61179202998755s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 70.61398443795042s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 71.41424173599808s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 72.21368840296054s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.0089447189821s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.21230761695188s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.61041103099706s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 76.41472068196163s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 77.21309638000093s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 78.0123741819989s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 78.60991781100165s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 81.20847197395051s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 82.00974764296552s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.21465755795361s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 84.80884309398243s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 85.60945827094838s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.40847159299301s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 87.2096562809893s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 87.41214041598141s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.01173981896136s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.8121108149644s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.61072983499616s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 91.20885237900075s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 93.20858329598559s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 94.00982567499159s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 94.81142703897785s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.61232668795856s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 96.41640018398175s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 98.40776657999959s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 99.00762283796212s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2044-20261220_113459-gcastarter_r04_01_asteroid_capitalist

Duration: 101.39s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 4.911959356391647/9.039498048950918/9.039498048950918 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=102.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~20.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~75.8s, death_or_restart ~20.6s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 5 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 4.911959356391647; p95 9.039498048950918; max 9.039498048950918 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 102.

### Detected problems

- **start_screen 0.2–5.0s (4.8s):** Initial title/instructions screen with Play button; one click starts gameplay.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.0s](../episodes/v2044-20261220_113459-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000100.jpg); actions: left mouse ×2, idle, a + left mouse, s + left mouse.
  - Cause (confirmed): Initial title screen awaiting Play click..
- **death_or_restart 80.8–101.4s (20.6s):** At 80.8 gameplay is active; by 83.8 the completed-run title screen reports $430. It persists through the final sample. Post-completion actions do not restart it; the screenshots show a Play button but no demonstrated successful click. No-input gaps within this period occur on the static lifecycle screen and are not active-gameplay inactivity.
  - Screenshots: [80.8s](../episodes/v2044-20261220_113459-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001616.jpg), [83.8s](../episodes/v2044-20261220_113459-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001676.jpg), [90.4s](../episodes/v2044-20261220_113459-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001808.jpg); actions: d+w + left mouse ×3, w + left mouse ×2.
  - Cause (confirmed): Gameplay ended and the completed-run title screen remained visible; attempted inputs did not visibly restart it..

### Visual summary

The run progressed from $0 to $430 and then reached the completed-run screen. Score samples confirm extended plateaus, but movement and lifecycle changes prevent labeling every repeated-action span as no visible result. Deterministic metrics: 15/15 strategic requests returned, mean latency 4.911959356391647 s, p95 9.039498048950918 s, max 9.039498048950918 s; 0 validation or execution failures. The discrepancy list records many requested-versus-observed key/button omissions while actual physical input remained confirmed; requested signatures should not be treated as actual input. No-input intervals at the end fall on the completed-run screen, not active gameplay. The supplied screenshot samples do not directly show the content of unreviewed intermediate request screenshots.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 34.3 words across 15 response(s).
- **Useful discoveries:** Response 0356a715e29e4ed58f4b303011656514 correctly notes the game controls (WASD/arrows to move, mouse aim/shoot) and associates a score increase with firing at enemies. The later evidence of score rising through $430 supports that shooting can earn points, though no exact aim-direction rule is established by the reviewed samples. Deterministic metrics show 15 findings, average 34.333333333333336 words.
- **Redundant or stale information:** Repeated recommendations to use right/up aim and movement continued after gameplay had ended. Later responses repeatedly restated $430 and advised restarting without evidence of restart success (5ad97896bbf246579a9646d19eb33f42, 8de27ec4ee9d424983a70e17be0b1755, 63e9b0070b7740188b48dc81736f6842, 07dfd3ce3db0497386c89c5064c0b180).
- **Incorrect observations:** Response fd43fb8917044585b3ffadc18c0ba240 claims the ship moved to the lower-left and aim missed the upper-right; the reviewed screenshot at 65.0 (gga-1:asteroid_capitalist:1300) visibly shows the player near center-left and score rising to $370 shortly afterward. The later claim that an ongoing game-over state needed restart is not evidence of a restart attempt succeeding; reviewed screenshots show the completed screen from 80.8 onward. Response 0356a715e29e4ed58f4b303011656514's claim that mouse aiming at enemies works is plausible but not directly isolated by the supplied screenshot/action comparisons.
- **Useful knowledge retained across calls:** The next findings retained score progression and continued recommending directional fire (d7f3bdd630d5450e9e2795e64797d094; 8dba548dd0974567a0c3aaba2614c241), but retained overconfident targeting assumptions and did not update them when progress stalled or lifecycle changed. Subsequent recommendations still targeted the supposed upper-right cluster after completion (5ad97896bbf246579a9646d19eb33f42 and later).
- **Recommended improvements:** Attach each finding to reviewed screenshot IDs and distinguish directly observed player location/score from inferred firing causality. Persist lifecycle state and suppress tactical recommendations after completion unless a confirmed Play input returns the game to active play. Compare requested signatures with confirmed physical input, explicitly flag omitted keys/buttons, and avoid attributing screenshot changes to omitted controls. Treat sampled score plateaus as bounded intervals and account for visible position changes; do not infer no-result or inactivity from sparse samples alone. Preserve deterministic latency and discrepancy metrics verbatim.

### LLM-generated scripts

Proposed: 20; registered: 20; rejected: 0.
- `aim-right-fire`: left at (0.75, 0.40) for 200ms; selected by the CPU 16 time(s).
- `aim-up-fire`: left at (0.50, 0.20) for 200ms; selected by the CPU 3 time(s).
- `move-right-fire`: d+left at (0.75, 0.40) for 200ms; selected by the CPU 12 time(s).
- `move-up-fire`: w+left at (0.50, 0.20) for 200ms; selected by the CPU 12 time(s).
- `aim-right-down-fire`: left at (0.75, 0.60) for 200ms; selected by the CPU 3 time(s).
- `move-right-down-fire`: d+s+left at (0.75, 0.60) for 200ms; selected by the CPU 3 time(s).
- `aim-right-up-fire`: left at (0.75, 0.20) for 200ms; selected by the CPU 27 time(s).
- `move-right-up-fire`: d+w+left at (0.75, 0.20) for 200ms; selected by the CPU 26 time(s).
- `aim-left-down-fire`: left at (0.25, 0.75) for 200ms; selected by the CPU 3 time(s).
- `move-left-down-fire`: a+s+left at (0.25, 0.75) for 200ms; selected by the CPU 3 time(s).
- `d-w-lmb-0.85-0.2`: d+w+left at (0.85, 0.20) for 200ms; selected by the CPU 3 time(s).
- `d-lmb-0.9-0.1`: d+left at (0.90, 0.10) for 200ms; selected by the CPU 3 time(s).
- `w-lmb-0.8-0.15`: w+left at (0.80, 0.15) for 200ms; selected by the CPU 3 time(s).
- `d-w-lmb-0.9-0.1`: d+w+left at (0.90, 0.10) for 200ms; selected by the CPU 12 time(s).
- `d-lmb-0.85-0.15`: d+left at (0.85, 0.15) for 200ms; selected by the CPU 3 time(s).
- `w-lmb-0.9-0.1`: w+left at (0.90, 0.10) for 200ms; selected by the CPU 12 time(s).
- `d-w-lmb-0.8-0.15`: d+w+left at (0.80, 0.15) for 200ms; selected by the CPU 0 time(s).
- `d-lmb-0.95-0.1`: d+left at (0.95, 0.10) for 200ms; selected by the CPU 0 time(s).
- `w-lmb-0.85-0.1`: w+left at (0.85, 0.10) for 200ms; selected by the CPU 0 time(s).
- `d-w-lmb-0.95-0.1`: d+w+left at (0.95, 0.10) for 200ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 1.634723289986141s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.638070605986286s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.440294628962874s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.046355176949874s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 6.837893300980795s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.641427388996817s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.435452573001385s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.431424618000165s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.652418122976087s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.444958417967428s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.268587355967611s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.492045002989471s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.3146917319973s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.713795084971935s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 18.315485945960972s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 19.359089835954364s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.97921886196127s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 20.610020295949653s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 21.220218074973673s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 22.383949548995588s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 22.98338757798774s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 24.02338703494752s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 24.811097657948267s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 25.647261981968768s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.84688266797457s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 27.45898928795941s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 28.446991312957834s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 29.050095090002287s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 29.64900229196064s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 30.267559100000653s: missing keys ['d', 's'], missing buttons ['left'], wheel mismatch=False.
- At 31.085672618995886s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 32.28720650897594s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 33.11347158899298s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 33.89968835294712s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 34.883199032978155s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 35.48105944797862s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.118578478985s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 36.734134914993774s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 37.343889232957736s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.944921823975164s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 39.138967958977446s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 39.74018569994951s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 40.728368790994864s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 41.332025449955836s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 42.157874644966796s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 42.960808856994845s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 43.77899914199952s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 44.389343224989716s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 45.58735547895776s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 46.58136107894825s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.17993041797308s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.99792269797763s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 49.22108394699171s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.00206743599847s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.
- At 50.82979497098131s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 51.406102125998586s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 52.007723117945716s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 53.19617228297284s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 54.02041046496015s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 54.81698864797363s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 56.054036555986386s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 57.251766006986145s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 57.85635650996119s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.69889617798617s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.490576308977325s: missing keys ['ArrowDown', 'd'], missing buttons [], wheel mismatch=False.
- At 62.3089750049985s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 63.0863624959602s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 63.683821861981414s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 64.67882345698308s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 65.47795589995803s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 66.7116998929996s: missing keys ['ArrowLeft', 'w'], missing buttons [], wheel mismatch=False.
- At 67.93340026697842s: missing keys ['ArrowDown', 's'], missing buttons [], wheel mismatch=False.
- At 68.74191558395978s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 69.54426414996851s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 71.13218703394523s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 71.73039855097886s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.35794766800245s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.95714106998639s: missing keys ['a', 's'], missing buttons ['left'], wheel mismatch=False.
- At 73.7832107199938s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 75.0035328840022s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.82486026798142s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 76.42757128499215s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 77.6451463389676s: missing keys ['ArrowUp', 's'], missing buttons [], wheel mismatch=False.
- At 78.44475282198982s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.
- At 79.73262744594831s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 80.69899705698481s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 81.30867393198423s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 81.93238848395413s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 82.54711247398518s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 83.1637725670007s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 83.78569294395857s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 84.39163550495869s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 85.3642666649539s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 85.96233178395778s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 86.58333290898008s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 90.36436253896682s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 90.98439331795089s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 94.96210491895908s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 95.56057991698617s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 96.19980047695572s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 99.57149005797692s: missing keys ['d', 'w'], missing buttons ['left'], wheel mismatch=False.
- At 100.16796683199937s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.

## off_line — v2044-20261220_113459-gcastarter_r04_02_off_line

Duration: 100.15s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.6287261230677057/2.864333072968293/2.864333072968293 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=104.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~15.8s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~3.6s across 3 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~80.0s, death_or_restart ~15.8s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 5 input-free; 2 repeated-action windows.
- **Strategic LLM latency:** mean 2.6287261230677057; p95 2.864333072968293; max 2.864333072968293 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 104.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Observed initial title screen prompting Space to start; Space was physically confirmed, and gameplay is active by the 4.4 s sample. No menu navigation issue is evident.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 13.6–25.8s (12.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [13.6s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000272.jpg), [17.8s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000356.jpg), [21.6s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000432.jpg); actions: Space, idle, ArrowUp, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 83.8–87.4s (3.6s):** Active gameplay at 70.4 s is followed by a title/restart screen at 83.8 s. Subsequent gameplay at 87.4 s confirms a restart. The interval includes active runs and cannot be attributed to a single death cause.
  - Screenshots: [83.8s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001676.jpg), [87.4s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001748.jpg); actions: Space, idle, ArrowDown+ArrowRight ×2, ArrowLeft+ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.4–5.4s (1.0s):** No-input interval is adjacent to active gameplay samples, but the intervening screenshot at 4.4 s shows the player still on the line and score 5 unchanged from 0.2 s. This is consistent with intentional waiting rather than a demonstrated failure to act.
  - Screenshots: [4.4s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000088.jpg), [9.2s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000184.jpg), [0.2s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 66.0–67.0s (1.0s):** The trace shows a no-input interval across samples spanning active play and a restart/title screen; it should not be labeled a gameplay failure because the visual state includes lifecycle transition.
  - Screenshots: [64.6s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001292.jpg), [70.4s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001408.jpg); actions: ArrowUp ×2, ArrowDown ×3, Space ×4, idle ×4, ArrowLeft+Space ×4, ArrowRight+Space ×2, ArrowDown+Space ×2, ArrowDown+ArrowRight ×2, ArrowUp+Space ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 69.0–70.6s (1.6s):** A trace gap overlaps active gameplay and a subsequent restart/lifecycle change. The supplied reviewed screenshots do not visually resolve the entire interval, so no-input gameplay ineffectiveness is unconfirmed.
  - Screenshots: [70.4s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001408.jpg), [64.6s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001292.jpg), [75.0s](../episodes/v2044-20261220_113459-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001500.jpg); actions: ArrowRight+Space ×4, idle ×4, ArrowDown, Space ×4, ArrowLeft+Space ×2, ArrowDown+Space ×2, ArrowDown+ArrowRight ×2, ArrowUp+Space ×2, ArrowLeft ×2, ArrowDown+ArrowLeft ×2, ArrowUp.
  - Cause (unknown): not established.

### Visual summary

The episode repeatedly enters gameplay, loses the run, and returns to title/restart screens. The score repeatedly changes, so actions cannot generally be called result-free. Visible input-result issues include prolonged off-line positioning (e.g. at 31.0 s and 35.6 s) despite active play and mixed directional actions, but the reviewed samples do not establish a single causal action. Requested key signatures often differ from confirmed physical input: the deterministic trace reports many executions with missing requested keys, including ArrowDown/ArrowRight and Space; actual input was nevertheless confirmed. There were 15 strategic LLM requests and responses, zero failures, with deterministic mean latency 2.6287261230677057 s, p95 2.864333072968293 s, and max 2.864333072968293 s. The trace reports many requested/executed discrepancies; no discrepancy should be interpreted as a confirmed total input failure.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 24e5197d1e1f4ef9a45be4d5a75fdb22 falls outside the problem interval
- no_input_active_gameplay: unknown execution f74c62d1b9d14f50b9de53f054f858bd cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 39.5 words across 15 response(s).
- **Useful discoveries:** Responses consistently identified score as time spent on the green line and noted the danger of orange hazards and value of blue pickups. They also retained the practical vertical-movement strategy. These are supported by the initial instructions on gga-1:off_line:4 and active screenshots; e.g. gga-1:off_line:88 shows the player on the line at score 5. Later responses correctly updated high-score context to 30 and then 39 (response_id 09171a225e0e47cd8599fc55fba517b7).
- **Redundant or stale information:** The repeated carried-forward statements that the player should stay on the line and avoid orange hazards are useful but become redundant across responses. Several responses retain generic claims without noting current player position, score, or restart state, despite cycling gameplay and title screens.
- **Incorrect observations:** Response 7679767f13f346e9babd2f9470c18d1e asserts horizontal steering causes death, which is not directly established by the supplied reviewed screenshots or executed-input evidence. Response 9618b65853934d328692ce9822846912 says the game restarted at score 3 and currently at 7, but the screenshot supplied for 35.6 s is a title/restart screen at 12; the claimed current score 7 is not supported by the reviewed set. Claims about sampled screenshots not in reviewed_screenshot_ids should not be treated as visually verified.
- **Useful knowledge retained across calls:** Core line/hazard/pickup knowledge persisted from response 7679767f13f346e9babd2f9470c18d1e through later responses including 09171a225e0e47cd8599fc55fba517b7. Later context did retain the high score reaching 30 and then 39, but did not consistently retain reliable current lifecycle/position observations. Deterministic metrics show 15 findings with mean 39.46666666666667 words each; all 15 requests received valid responses.
- **Recommended improvements:** Persist compact, evidence-tagged state: latest reviewed screenshot/time, gameplay versus title/restart, displayed score/high score, and player offset from the line. Keep game-rule hypotheses separate from verified observations: phrase horizontal steering as a risk unless directly confirmed. Before recommending scripts, compare requested key signatures against confirmed physical feedback and call out missing keys without assuming the entire action failed. Restrict visual claims to reviewed screenshot IDs; label extrapolation from omitted frames as uncertain. Carry forward only changed facts and the prior actionable strategy rather than repeating the same rule text.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.2125052629853599s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0130871889996342s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.811931032978464s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412047419988085s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.212383400008548s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.011392921966035s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.815318189968821s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.41180737799732s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.21485946100438s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.017001427011564s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.813429309986532s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.616607022006065s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.214120935997926s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.01199786696816s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.816546187968925s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.611167906958144s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 20.211763992963824s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 20.813087643007748s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.015364669961855s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.614975350967143s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 23.415171633008868s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.015205957985017s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.811456525989342s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.611091658007354s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.410750062961597s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.210722889984027s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.81117365998216s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.41098945197882s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.01158267399296s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.8108055209741s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 33.611031129956245s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 35.613493372977246s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.41181979200337s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 36.613976146967616s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.211066088988446s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.81003969797166s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 39.41026474698447s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 40.211733968986664s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.012368075957056s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 41.812963750970084s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.61162961600348s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 43.21002542396309s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.80964389798464s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.60979951097397s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 45.41566890000831s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.413591259974055s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.21351320896065s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 49.01182744198013s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 49.61389255395625s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.609229674970265s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 52.210713828972075s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.815551647974644s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.61290512298001s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.41117998899426s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.01013289496768s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 55.609520055993926s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 56.41061874397565s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.20943128201179s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.412817661999725s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 59.01284897897858s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.812257047975436s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.416838813980576s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 61.00990470597753s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.61306754895486s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.60912241600454s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 64.41553875501268s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 65.2194533799775s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 67.00925769796595s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 67.80901046498911s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 68.60939593997318s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 70.61276034801267s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.41417736298172s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 72.41064404597273s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 73.21403614996234s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.20855709299212s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 76.00938553799642s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.81227368098916s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.61234000796685s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 79.60998877498787s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 80.20835985196754s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 81.00867883698083s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 81.60896489897277s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 82.41488731396385s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 83.21082843496697s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 83.41757336701266s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.00885221996577s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 85.60982319095638s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.20910323999124s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.8090953459614s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.40904830797808s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.00913351896452s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.81375429796753s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 89.61210119200405s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.61172428698046s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.20847111498006s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.80836846696911s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 92.40798133600038s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.01036905299406s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 93.21421830297913s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 94.81224979396211s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.61643945198739s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 96.41325761401094s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 97.00819827796659s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.60868653398938s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2044-20261220_113459-gcastarter_r05_01_asteroid_capitalist

Duration: 100.83s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 5.047457687133768/8.274905551981647/8.274905551981647 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=3; execution failures=0; confirmed requested/executed discrepancies=75.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~32.0s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~63.6s, death_or_restart ~32.0s, start_screen ~5.0s.
- **Trace candidates for visual confirmation:** 7 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 5.047457687133768; p95 8.274905551981647; max 8.274905551981647 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 3; execution 0; input discrepancies 75.

### Detected problems

- **start_screen 0.2–5.2s (5.0s):** Initial title/instruction screen; a start click was issued and gameplay was active by the next sampled screenshot.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.2s](../episodes/v2044-20261220_113459-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000104.jpg); actions: left mouse ×2, idle, a + left mouse, s + left mouse.
  - Cause (confirmed): Start-screen transition after click; physical click is confirmed..
- **death_or_restart 67.8–99.8s (32.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [67.8s](../episodes/v2044-20261220_113459-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001356.jpg), [71.2s](../episodes/v2044-20261220_113459-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001424.jpg), [74.8s](../episodes/v2044-20261220_113459-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001496.jpg); actions: left mouse ×4, d.
  - Cause (unknown): not established.

### Visual summary

Gameplay began after the initial title screen, earned $380, and reached a completion/title screen by 67.8s. The game then stayed on that screen while inputs continued; the final sample shows a fresh round with score reset. Strategic analysis returned 15 findings (average 32.733333333333334 words). Deterministic model latency: mean 5.047457687133768s, p95 8.274905551981647s, max 8.274905551981647s. Three scripts failed validation; execution failures were zero. Repeated actions produced visible score changes in many intervals, so they are not labeled no-result. Requested signatures often included left-click, but confirmed physical observations showed no held mouse button in many executions; the trace establishes requested/observed discrepancies but not a direct gameplay cause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 32.7 words across 15 response(s).
- **Useful discoveries:** The initial reviewed frame is a title/Play screen with explicit WASD/arrow movement and mouse aim/shoot instructions (response ec16d820d4c94927924ef7a131645f2e). Combat and score progression were directly visible in reviewed samples; e.g. score 20 at gga-1:asteroid_capitalist:208 and score 50 at :392. The later reviewed completion screen shows $380 and a Play button (:1356, :1424).
- **Redundant or stale information:** The repeated later instruction to restart with start-click-center was stale while the reviewed completion screen continued unchanged; later output continued recommending it without evidence that it had executed. Requested screenshots outside reviewed_screenshot_ids are not verified here.
- **Incorrect observations:** The claim that the player died and returned to menu is unsupported and contradicted by the visible completion text 'Congratulations, you earned $380' at :1356/:1424. The actual end screen is completion/title, not a death screen. Spatial claims about ship drift or enemy clustering based on unreviewed requested screenshots should not be treated as visually verified.
- **Useful knowledge retained across calls:** The findings correctly retained the $380 completion state and recommended a start action in responses 92e0711cd74b47ebb14e58181a993b00 and 12440ca08668403082199790493dfa2e, but treated completion as death/menu and repeated the recommendation despite no visible transition in :1424/:1496. The final reviewed :1996 shows a new round, though this does not establish which specific input caused it.
- **Recommended improvements:** Require strategy summaries to distinguish completion from death using visible screen text and classify lifecycle before recommending restart. Track whether a recommended action was physically confirmed and whether a subsequent reviewed screenshot changed state. Gate conclusions on reviewed_screenshot_ids; explicitly label unreviewed screenshot-based claims as unverified. For input mismatches, compare requested signatures with confirmed observations and describe the discrepancy without asserting causality. Preserve the deterministic finding count and latency metrics verbatim.

### LLM-generated scripts

Proposed: 28; registered: 24; rejected: 4.
- `aim-right-fire`: left at (0.80, 0.50) for 200ms; selected by the CPU 24 time(s).
- `aim-up-fire`: left at (0.50, 0.20) for 200ms; selected by the CPU 3 time(s).
- `aim-down-fire`: left at (0.50, 0.80) for 200ms; selected by the CPU 3 time(s).
- `aim-left-fire`: left at (0.20, 0.50) for 200ms; selected by the CPU 12 time(s).
- `aim-upright-fire`: left at (0.75, 0.25) for 200ms; selected by the CPU 12 time(s).
- `aim-downright-fire`: left at (0.75, 0.75) for 200ms; selected by the CPU 6 time(s).
- `aim-upleft-fire`: left at (0.25, 0.25) for 200ms; selected by the CPU 0 time(s).
- `aim-downleft-fire`: left at (0.25, 0.75) for 200ms; selected by the CPU 0 time(s).
- `aim-center-fire`: left at (0.50, 0.50) for 200ms; selected by the CPU 0 time(s).
- `aim-far-right-fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 0 time(s).
- `move-left-fire`: a at (0.20, 0.50) for 300ms; left at (0.20, 0.50) for 200ms; selected by the CPU 28 time(s).
- `move-up-fire`: w at (0.50, 0.20) for 300ms; left at (0.50, 0.20) for 200ms; selected by the CPU 14 time(s).
- `move-right-aim-right-fire`: d for 200ms; left at (0.80, 0.50) for 200ms; selected by the CPU 54 time(s).
- `move-up-aim-upright-fire`: w for 200ms; left at (0.75, 0.25) for 200ms; selected by the CPU 12 time(s).
- `move-down-aim-downright-fire`: s for 200ms; left at (0.75, 0.75) for 200ms; selected by the CPU 24 time(s).
- `move-up-aim-right-fire`: w for 200ms; left at (0.80, 0.50) for 200ms; selected by the CPU 36 time(s).
- `move-right-aim-upright-fire`: d for 200ms; left at (0.75, 0.25) for 200ms; selected by the CPU 0 time(s).
- `move-right-aim-upright-fire-long`: d at (0.75, 0.25) for 400ms; left at (0.75, 0.25) for 300ms; selected by the CPU 0 time(s).
- `move-right-aim-downright-fire-long`: d at (0.75, 0.75) for 400ms; left at (0.75, 0.75) for 300ms; selected by the CPU 0 time(s).
- `move-left-aim-left-fire-long`: a at (0.20, 0.50) for 400ms; left at (0.20, 0.50) for 300ms; selected by the CPU 0 time(s).
- `move-up-aim-left-fire-long`: w at (0.20, 0.50) for 400ms; left at (0.20, 0.50) for 300ms; selected by the CPU 0 time(s).
- `move-up-aim-upright-fire-long`: w at (0.75, 0.25) for 400ms; left at (0.75, 0.25) for 300ms; selected by the CPU 8 time(s).
- `move-right-aim-center-fire`: d for 200ms; left at (0.80, 0.50) for 200ms; selected by the CPU 6 time(s).
- `move-right-aim-downright-fire`: d for 200ms; left at (0.75, 0.75) for 200ms; selected by the CPU 6 time(s).

### Requested versus executed inputs

- At 1.6180285830050707s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.8164825089625083s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.617001608014107s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.2183863510144874s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.016897825000342s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 7.823060761962552s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 8.619142757961527s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.613676540961023s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.82533424795838s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.630468358984217s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.449652131996118s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.661896936013363s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.47626612399472s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 17.941774423001334s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 19.11119270598283s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.712765712989494s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 20.33646445098566s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 20.941434776003007s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 21.567765634972602s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 22.183512307994533s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 22.811531777959317s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 23.426418227958493s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 24.41380574001232s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 25.013953696005046s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 25.654620006971527s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 26.268769675982185s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.66936702799285s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 29.094788777991198s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 29.897499618993606s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 31.079923023004085s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 31.677241041965317s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 32.277050478965975s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 32.91831442801049s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 34.119780559965875s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.32093469897518s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 36.897771971009206s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.49680561496643s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 38.13580871501472s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 39.551732366962824s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.96019593800884s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 42.529662074986845s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 43.74837906297762s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 44.95787430397468s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.191014378971886s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.18027896399144s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 48.59145390900085s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 49.19691669999156s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 50.412911279010586s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 51.626853747991845s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.19479223899543s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 54.41881922096945s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 55.01834746700479s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 58.00279811397195s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.593898134015035s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.02587244298775s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.833289760979824s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 63.27410862600664s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 64.0730042209616s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 64.87487015197985s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 66.66716996801551s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.87632407300407s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 68.47798692598008s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.67607622401556s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 71.26287206698908s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 72.49270175897982s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.6894028870156s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 74.30166681396076s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 76.89498210599413s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.6995665729628s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 83.69844433298567s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 86.95289505895926s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 88.1199204819859s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.11302584700752s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 93.72182568599237s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 98.92002738796873s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.

## off_line — v2044-20261220_113459-gcastarter_r05_02_off_line

Duration: 100.22s; visual review: `complete`.

### Trace metrics

Strategic LLM: 15 requests; 15 responses; latency mean/p95/max = 2.5243117285310293/2.7973163060378283/2.7973163060378283 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=97.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~29.6s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~66.2s, death_or_restart ~29.6s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 6 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 2.5243117285310293; p95 2.7973163060378283; max 2.7973163060378283 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 97.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** The episode begins on the OFF LINE title screen; Space is requested and physically confirmed, and the next sampled screenshot shows active gameplay.
  - Screenshots: [0.2s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): Start screen awaited the Space start input..
- **death_or_restart 39.4–56.6s (17.2s):** Repeated restarts/title-screen state interrupted gameplay. At 39.4s the screenshot is already a restart screen with score 13; subsequent reviewed samples at 43.4, 47.6 and 52.4 remain on that screen, with score changes but no demonstrated active gameplay. Space attempts are included in the trace. The repeated Space-only candidate is not classified as having no visible result because score values change across screenshots; those changes alone do not establish that Space caused the changes.
  - Screenshots: [39.4s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000788.jpg), [43.4s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000868.jpg), [47.6s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000952.jpg); actions: Space, idle ×2, ArrowLeft+ArrowUp, ArrowRight+ArrowUp.
  - Cause (likely): not established.
- **death_or_restart 87.4–99.8s (12.4s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [87.4s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000001748.jpg), [91.4s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000001828.jpg), [95.6s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000001912.jpg); actions: idle, ArrowRight+Space ×2, ArrowUp+Space, ArrowLeft.
  - Cause (unknown): not established.
- **no_input_active_gameplay 4.4–5.4s (1.0s):** Trace flags an input-free interval overlapping active gameplay visible at 4.4s; the player is on the line and the evaluator score rises from 5 at 4.2s to 11 at 5.2s. This appears to be passive score accumulation rather than proven neglect; execution records include no-key actions, not confirmed physical input.
  - Screenshots: [4.4s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000088.jpg), [8.8s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000176.jpg), [0.2s](../episodes/v2044-20261220_113459-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space ×4, idle ×5, ArrowDown+ArrowLeft ×2, ArrowRight+Space ×2, ArrowUp+Space ×2, ArrowUp ×2, ArrowRight ×2, ArrowDown+Space ×2, ArrowDown ×2, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.

### Visual summary

The run repeatedly reaches active gameplay and gains score, but repeatedly returns to the title/restart screen. The supplied reviewed screenshots do not establish a menu separate from the title/restart screen. The long Space-only and no-key repeated-action candidates overlap restart-screen observations, but score changes mean they cannot be labeled repeated actions with no visible result. Of 15 strategic LLM findings, all 15 received responses; mean latency is 2.5243117285310293s, p95 2.7973163060378283s, max 2.7973163060378283s, with zero reported failures/timeouts/invalid/unanswered. Deterministic script metrics show zero validation or execution failures. Requested/observed discrepancies include many missing requested arrow/Space keys; actual input is confirmed true in those records, so the requested signatures cannot be treated as wholly delivered. The available interval-level excerpts do not provide exact physical-input confirmation for every candidate action.

### Strategic LLM Memory

- **Average findings length:** 38.9 words across 15 response(s).
- **Useful discoveries:** The title screen itself supplies reliable mechanics: score is time spent on the line, staying on the green line preserves health, blue squares increase health, and orange squares drain it quickly. Response bb6286f168184e84904617b510cdeee6 correctly captured these mechanics and recognized repeated score resets/high-score retention. Later responses also track a high score of 40 (3ec0b5086c3d4131aafc01d4892b7057, c949ac3699814bc9ac4b9a7dcc02251f).
- **Redundant or stale information:** The line/health/blue-orange-square explanation and repeated recommendation to use ArrowUp and Space restart recur through nearly every response without meaningful new strategy. The claim that ArrowUp is effective should be revisited against repeated low-score deaths and player positions; it is not a durable guarantee.
- **Incorrect observations:** Response bb6286f168184e84904617b510cdeee6 and later findings say the strategy uses ArrowUp to stay centered, but screenshots show substantial score variation and repeated lifecycle resets. The screenshots do support score resets with high score retained, but not the stated specific death causes (health drain from leaving line or collision with orange squares) for each death. Score changes on title screens at 868, 1048 and 1828 cannot be assumed to be active-game progress or caused by Space. Submitted strategic execution flags often say physical_execution_confirmed=false, while the deterministic discrepancy list separately reports actual_input_confirmed=true for many executions; these are different evidence fields and should not be conflated.
- **Useful knowledge retained across calls:** Useful rule knowledge persisted across responses: later findings retain the line, health, obstacle and restart/high-score mechanics from the initial finding (e.g. 625d031bd82946cf82622a11ea0aeba5, 3ec0b5086c3d4131aafc01d4892b7057). However, responses largely repeat the same generic strategy rather than revising it in response to repeated restart screens, low scores, and documented requested-versus-observed key discrepancies.
- **Recommended improvements:** Separate direct screenshot observations from inferred mechanics and causal explanations. Track each screenshot state and score delta explicitly, and do not interpret score changes on title/restart screens as gameplay progress. Treat request screenshot IDs absent from reviewed_screenshot_ids as unverified; use only the supplied reviewed frames for visual claims. Before repeating a strategy, compare its predicted player position/lifecycle outcome with subsequent frames and flag repeated failures. Report requested-versus-observed physical inputs using deterministic discrepancy records, without treating requested keys as delivered when absent. Preserve concise stable mechanics, but replace repeated generic recommendations with evidence-driven strategy updates.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.211761231010314s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0107775950455107s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8116697320365347s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.4099368280149065s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.210847570037004s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.010521552991122s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.813311806006823s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.410529917047825s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.21280146704521s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.015544094028883s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 11.814636389026418s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 12.615296397008933s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.21442279103212s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.011664609017316s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.816007854999043s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 19.610661846003495s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 20.210758214991074s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.011365420010407s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.81137429299997s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 22.613019770011306s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.415064036031254s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 24.213761861028615s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 24.415360669023357s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.009797308011912s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.809899501036853s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.609837657015305s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.419481934048235s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.413866567017976s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 31.010409744048957s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.80948409199482s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 35.01377220900031s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.81201080203755s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 36.609244899998885s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.20875750499545s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.808482910040766s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 38.60924043203704s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 40.613032847992145s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 41.41307184501784s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.21421323204413s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 42.80849917803425s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.01405241404427s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 44.609311907028314s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 45.41109364799922s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.210984721023124s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.01525441504782s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 49.009581096994225s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.80953511100961s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 50.60854091704823s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 53.211656085040886s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 54.01222148002125s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 54.80983520502923s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 56.80860129802022s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.608463356038556s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 58.411450010025874s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.60888909304049s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 61.208997191046365s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.80851197504671s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 62.60954634699738s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.408455460041296s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 64.20965978200547s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.4182455050177s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.01121123699704s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 66.80804042803356s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 67.40775933803525s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 70.20936162699945s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 71.01187595399097s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.81054370099446s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 72.60832017601933s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.81062994903186s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.4076511360472s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.20740552502684s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.00942225201288s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.81309732299997s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 77.61761618801393s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 78.40841238299618s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 79.0071560399956s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.00739119300852s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.8071894189925s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 83.61530890804715s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 84.41045739804395s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 85.00735710700974s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.80694105400471s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.6082914880244s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 86.81222872802755s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.40906077204272s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 89.21077239600709s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.0111645940342s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.80654669803334s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.0099094210309s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.6068959000404s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.40668005903717s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 94.21538866200717s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.01165611104807s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 95.21618110704003s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.80653345899191s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 97.40687028702814s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 99.00639152503572s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
