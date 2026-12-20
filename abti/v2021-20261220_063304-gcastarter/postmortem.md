# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist

Duration: 100.30s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 13.053662958391943/17.7283232419868/17.7283232419868 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~76.9s, death_or_restart ~13.6s, start_screen ~8.4s.
- **Trace candidates for visual confirmation:** 4 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 13.053662958391943; p95 17.7283232419868; max 17.7283232419868 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 1.4–9.8s (8.4s):** The title screen is visible at 1.4 and 4.6 seconds. Inputs were issued during this period, but the sampled screen remained on the title screen; gameplay first appears at 9.8 seconds. The exact transition time lies between the adjacent screenshots.
  - Screenshots: [1.4s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000028.jpg), [4.6s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000092.jpg), [9.8s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000196.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 65.0–78.6s (13.6s):** The post-run title screen appears at 74.0 seconds showing congratulations and earnings of 290, and remains at 78.6 seconds. A new active run is visible at 83.0 seconds. The transition is bounded by adjacent samples; the title screen duration is approximate.
  - Screenshots: [65.0s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001300.jpg), [69.2s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001384.jpg), [74.0s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001480.jpg); actions: ArrowUp+w, ArrowLeft+w, s + left mouse, d+s, a + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 21.6–22.6s (1.0s):** Trace flags an input-free interval, but the supplied adjacent screenshots are at 18.4 and 23.4 seconds and show score increasing from 40 to 60 across that span. No screenshot directly establishes that this specific interval was active gameplay without input; intentional waiting cannot be ruled out.
  - Screenshots: [23.4s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000468.jpg), [18.4s](../episodes/v2021-20261220_063304-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000368.jpg); actions: left mouse ×14, s + left mouse, ArrowRight+ArrowUp, w + left mouse, idle, d + left mouse, ArrowDown+ArrowRight, ArrowLeft, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

The first sampled screens are the title screen; gameplay begins by 9.8 seconds. Scores and player positions change during many repeated inputs, so those sequences are not classified as repeated actions without visible results. A post-run title screen appears around 74 seconds, followed by a new run by 83 seconds. Trace metrics report strategic response latency mean 13.053662958391943 seconds, p95 17.7283232419868 seconds, max 17.7283232419868 seconds (5 requests, all answered). There were no script execution failures. Requested-versus-observed discrepancies include missing requested ArrowUp or ArrowLeft keys and missing requested left-button holds; all listed discrepant executions still have actual physical input confirmed. No cause is inferred from those discrepancies alone.

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `strategy-strafe-left-fire-right`: a+left at (0.90, 0.35) for 600ms; selected by the CPU 2 time(s).
- `strategy-sidestep-fire-center`: d+left at (0.50, 0.50) for 600ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 1.620194026036188s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 2.0175160840153694s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.40256664599292s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.8013050330337137s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.2194526940002106s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.068744923046324s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.468440426047891s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.867697597015649s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.284079322998878s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.70136517600622s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2021-20261220_063304-gcastarter_r01_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 6 requests; 6 responses; latency mean/p95/max = 9.836535669513978/17.030938076029997/17.030938076029997 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=37.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~71.5s across 5 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~24.6s, death_or_restart ~71.5s, start_screen ~3.4s.
- **Trace candidates for visual confirmation:** 24 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 9.836535669513978; p95 17.030938076029997; max 17.030938076029997 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 37.

### Detected problems

- **start_screen 0.6–4.0s (3.4s):** Episode begins at the title screen. Space is pressed at 0.395s, but active gameplay is not visible until the later sample; bounded by the adjacent screenshots.
  - Screenshots: [0.6s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [4.0s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000080.jpg); actions: idle, ArrowRight+ArrowUp ×2, ArrowDown+ArrowLeft, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 9.8–13.2s (3.4s):** Gameplay transitions to the title/restart screen between the last live-play and first restart-screen samples; the score has fallen to 8.
  - Screenshots: [9.8s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000196.jpg), [13.2s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000264.jpg); actions: Space, idle ×3, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 16.0–18.4s (2.4s):** Active gameplay at the prior sample has become the restart screen; score falls from 15 to 2. The changed score/lifecycle is a result, not a no-result repeated-action segment.
  - Screenshots: [16.0s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000320.jpg), [18.4s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000368.jpg); actions: ArrowRight, idle ×3, Space.
  - Cause (unknown): not established.
- **death_or_restart 25.2–57.4s (32.2s):** Title/restart screen persists after gameplay with score 29. Repeated empty-input execution and a long input-free span show no restart; this may be intentional waiting on the restart screen, not active-gameplay inactivity.
  - Screenshots: [25.2s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000504.jpg), [27.4s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000548.jpg), [29.6s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000592.jpg); actions: idle ×2, ArrowDown, ArrowLeft+Space, ArrowRight+Space.
  - Cause (unknown): not established.
- **death_or_restart 64.0–67.4s (3.4s):** The title/restart screen appears with score/highscore 32 after active play at score 24.
  - Screenshots: [64.0s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001280.jpg), [67.4s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001348.jpg); actions: Space, idle, ArrowDown+ArrowLeft, ArrowRight, ArrowLeft+Space.
  - Cause (unknown): not established.
- **death_or_restart 70.0–100.1s (30.1s):** Gameplay has returned to the title/restart screen; score drops from 9 to 9? The intervening live sample is absent, so transition is bounded by adjacent screenshots and cause is undetermined.
  - Screenshots: [70.0s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001400.jpg), [72.2s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001444.jpg), [74.4s](../episodes/v2021-20261220_063304-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001488.jpg); actions: ArrowDown, ArrowRight, idle ×2, ArrowUp.
  - Cause (unknown): not established.

### Visual summary

Gameplay briefly starts and produces score changes, with multiple returns to the title/restart screen. The most notable ineffective span is the long restart-screen persistence after score 29 and again after score 9; screenshots do not show active play during those spans. Score progresses during some no-input active intervals, so those may be intentional autonomous waiting. Deterministic trace metrics report 6 strategic requests/responses, mean latency 9.836535669513978s, p95/max 17.030938076029997s, and 0 failures/timeouts. Many requested keys were absent from observed key feedback, but actual physical input is confirmed for those executions; no direct causal link to the observed deaths or stalls is established.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 4.410329026984982s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.811455464980099s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.211160645005293s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.812442197988275s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.211180740967393s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.611371924984269s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.011503566987813s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.610268966993317s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.40996790799545s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.810387409990653s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.010358038998675s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 26.409481008013245s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.810086920973845s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.00921006000135s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.409686889965087s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.80994514998747s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.010192740010098s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.41091850801604s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.809911062009633s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.009902051999234s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.40929938596673s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.80916382698342s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.0092416589614s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 68.20938864897471s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.60862191696651s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 69.80900782399112s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.20967831998132s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 70.61242636601673s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.8081658600131s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.20830050099175s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 72.60787562199403s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 73.8079007230117s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.20917136501521s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 74.60890364996158s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 75.80857685301453s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.20776771201054s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.60839887498878s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2021-20261220_063304-gcastarter_r02_01_asteroid_capitalist

Duration: 100.37s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 4 responses; latency mean/p95/max = 14.094454918507836/15.33865378901828/15.33865378901828 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~7.2s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~83.8s, death_or_restart ~7.2s, start_screen ~8.0s.
- **Trace candidates for visual confirmation:** 4 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 14.094454918507836; p95 15.33865378901828; max 15.33865378901828 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 1.4–9.4s (8.0s):** The game remained on the title screen through the 4.4 s sample; the Play screen was still visible at 9.4 s, before gameplay appeared by 13.6 s. This is an observed start-screen interval, not evidence that inputs were ignored throughout the unsampled interval.
  - Screenshots: [1.4s](../episodes/v2021-20261220_063304-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000028.jpg), [4.4s](../episodes/v2021-20261220_063304-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000088.jpg), [9.4s](../episodes/v2021-20261220_063304-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000188.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 93.2–100.4s (7.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [93.2s](../episodes/v2021-20261220_063304-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001864.jpg); actions: none recorded.
  - Cause (unknown): not established.

### Visual summary

The episode starts on the title/Play screen and enters active gameplay by 9.4–13.6 s. Score rises from $0 to $730, with many repeated firing inputs coinciding with score increases, so those sequences are not ineffective. The game ends on a completion screen. Deterministic metrics: strategic requests 5, responses 4, unanswered 1; response latency mean 14.094454918507836 s, p95/max 15.33865378901828 s. No script validation or execution failures; 10 requested/observed input discrepancies are listed, each with actual physical input confirmed. Examples include requested ArrowUp missing from observed keys (3ce90fa9424846d7ba6b576f77ec8fa5) and requested left button absent in observed held buttons (1a94e889d7704a87821e4e9809a9c711); these establish signature discrepancies, not necessarily failed game effects.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `strafe-left-fire-right`: a+left at (0.90, 0.35) for 500ms; selected by the CPU 4 time(s).
- `diagonal-evasion-fire-cluster`: a+s+left at (0.65, 0.40) for 400ms; selected by the CPU 2 time(s).
- `retreat-up-left-fire-right`: w+a+left at (0.85, 0.35) for 400ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 1.6198969120159745s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 2.019750608014874s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.4188448290224187s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.84008522197837s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.2354200349655002s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.086953515012283s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.486239275021944s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.8677781709702685s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.285972486017272s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.6685712009784766s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2021-20261220_063304-gcastarter_r02_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 7 responses; latency mean/p95/max = 8.51049804314971/16.48542451800313/16.48542451800313 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=22.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~2.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~83.3s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.4s across 2 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~14.0s, death_or_restart ~83.3s, start_screen ~2.2s.
- **Trace candidates for visual confirmation:** 14 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 8.51049804314971; p95 16.48542451800313; max 16.48542451800313 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 22.

### Detected problems

- **start_screen 0.6–2.8s (2.2s):** Episode begins on the OFF LINE title/start screen before active gameplay; a confirmed Space input is followed by active play.
  - Screenshots: [0.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000012.jpg), [2.8s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000056.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 4.6–6.0s (1.4s):** Gameplay ended and the title/restart screen appeared with score 12. Exact transition is bounded by the prior active sample and this screen; supplied trace confirms physical inputs in the interval but does not establish a specific cause.
  - Screenshots: [4.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000092.jpg), [6.0s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000120.jpg); actions: ArrowLeft, Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 10.2–12.6s (2.4s):** Gameplay ended before the title/restart screen at 10.2 seconds, showing score 8. No direct evidence identifies the cause.
  - Screenshots: [10.2s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000204.jpg), [12.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000252.jpg); actions: idle ×2, ArrowDown, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 16.2–19.8s (3.6s):** Active play at 14.6 seconds is followed by a title/restart screen at 16.2 seconds with score 15.
  - Screenshots: [16.2s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000324.jpg), [17.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000352.jpg), [19.8s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000396.jpg); actions: idle ×3, Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 24.2–100.1s (75.9s):** Gameplay at 24.2 seconds ended by the title/restart screen at 25.6 seconds, with score 29. The restart screen persists thereafter, including the final sample.
  - Screenshots: [24.2s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000484.jpg), [25.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000512.jpg), [27.0s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000540.jpg); actions: ArrowUp, ArrowRight, idle ×3.
  - Cause (unknown): not established.
- **no_input_active_gameplay 12.8–14.0s (1.2s):** No input was observed within this interval, but active gameplay is only sampled at 12.6 and 14.6 seconds; score rises to 15 and player changes position across these samples, so the game was progressing and this may reflect delayed/omitted sampling rather than a wholly inactive interval.
  - Screenshots: [12.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000252.jpg), [14.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000292.jpg), [16.2s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000324.jpg); actions: ArrowRight+Space, ArrowLeft, ArrowDown+ArrowLeft, idle ×8, Space ×3, ArrowDown ×2, ArrowDown+ArrowRight ×2, ArrowLeft+ArrowUp, ArrowUp, ArrowRight.
  - Cause (unknown): not established.
- **no_input_active_gameplay 22.4–23.6s (1.2s):** Both bounding samples show active gameplay with score increasing from 16 to 29 across the span, so the no-input interval appears to be intentional waiting during continuing play, not visible stagnation.
  - Screenshots: [21.8s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000436.jpg), [24.2s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000484.jpg), [25.6s](../episodes/v2021-20261220_063304-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000512.jpg); actions: Space ×2, idle ×6, ArrowUp ×7, ArrowDown+ArrowRight, ArrowDown+ArrowLeft, ArrowDown ×3, ArrowRight ×2.
  - Cause (unknown): not established.

### Visual summary

The episode begins at the title screen, has several short active runs (scores reach 12, 8, 15, and 29), and repeatedly returns to the title/restart screen. The final run ends by about 25.6 seconds; the remaining samples show an unchanged restart screen through the 100.12-second episode end. No active-gameplay inactivity should be inferred during that long final wait. Deterministic metrics report 8 strategic requests, 7 responses, one unanswered request, mean latency 8.51049804314971 s and p95/max 16.48542451800313 s. There were no script validation or execution failures, but the supplied discrepancy list records requested keys absent from physical-input observations; physical confirmation alone does not verify the requested directional/Space key signatures.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `line-dodge-left-return`: ArrowLeft for 200ms; ArrowRight for 200ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 4.411833702004515s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.812145182979293s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.2116061670240015s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.811281047994271s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.211288911988959s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.612458163988777s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.01205632602796s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.610650604008697s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.411173342028633s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.811776551010553s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.011565897031687s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 26.411078959994484s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.810752263991162s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.010531592008192s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.410166312998626s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.80992787302239s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.011065200029407s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.413941535982303s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.810441453999374s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.01091944199288s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.40991370100528s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.81043225200847s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist

Duration: 100.30s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 9.570310290262569/17.66494689602405/17.66494689602405 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~0.5s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~4.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~89.6s, death_or_restart ~0.5s, start_screen ~8.2s.
- **Trace candidates for visual confirmation:** 4 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 9.570310290262569; p95 17.66494689602405; max 17.66494689602405 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 2.0–10.2s (8.2s):** The game remained on the title screen through the 10.2 s sample despite repeated left-click actions; gameplay is first visible at the next sample (14.6 s), so the interval is bounded approximately by adjacent samples.
  - Screenshots: [2.0s](../episodes/v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000040.jpg), [5.0s](../episodes/v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000100.jpg), [10.2s](../episodes/v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000204.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 99.8–100.3s (0.5s):** The game transitions from active gameplay to a completed/title screen displaying $530 earned; transition is bounded by these samples, with no evidence of death or a restart.
  - Screenshots: [99.8s](../episodes/v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg); actions: none recorded.
  - Cause (unknown): not established.
- **no_input_active_gameplay 94.4–99.0s (4.6s):** No input is observed during this interval. The last gameplay sample at 91.6 s shows an active screen; the next sample at 99.8 s is the completed title screen with $530 earned. Exact transition time is unknown, and this may be intentional waiting for episode completion rather than gameplay neglect.
  - Screenshots: [99.8s](../episodes/v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg), [91.6s](../episodes/v2021-20261220_063304-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001832.jpg); actions: w + left mouse ×2, d + left mouse ×3, left mouse ×3, ArrowRight+w, ArrowLeft+ArrowUp, ArrowUp, a + left mouse.
  - Cause (unknown): not established.

### Visual summary

Gameplay starts after the title screen and earns $530, with score gains throughout the episode. The ship loses health, but no standalone death or restart screen is shown; the final title-style screen explicitly reports completion and the earned total. Action signatures frequently mismatch confirmed physical feedback (missing keys or left button in 10 discrepancies), while physical input is nevertheless confirmed; the discrepancy metrics do not establish causation. Strategic model latency is deterministic: 8 responses, mean 9.5703 s, p95/max 17.6649 s. Several sampled score plateaus occur, but visible score gains within the broader candidate intervals prevent labeling those runs as continuous no-result action periods.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `attack-right-while-evading-up-left`: w+a+left at (0.88, 0.40) for 1000ms; selected by the CPU 6 time(s).

### Requested versus executed inputs

- At 2.2189168189652264s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 2.620241566968616s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 3.020755523000844s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.4346180869615637s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.8547571829985827s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.512200393015519s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.903625616978388s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.303550135984551s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.71797916298965s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.137288112018723s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2021-20261220_063304-gcastarter_r03_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 7.71194842299883/17.34229260898428/17.34229260898428 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=22.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~2.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~83.3s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~14.0s, death_or_restart ~83.3s, start_screen ~2.2s.
- **Trace candidates for visual confirmation:** 19 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 7.71194842299883; p95 17.34229260898428; max 17.34229260898428 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 22.

### Detected problems

- **start_screen 0.6–2.8s (2.2s):** Initial OFF LINE title screen with “press space to start.” Space was executed and confirmed, after which gameplay was visible by 2.8s.
  - Screenshots: [0.6s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000012.jpg), [2.8s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000056.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 4.6–6.0s (1.4s):** Gameplay ended and the title/restart screen appeared with score 12. This follows executed movement/jump inputs; the precise cause of death is not established.
  - Screenshots: [4.6s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000092.jpg), [6.0s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000120.jpg); actions: ArrowLeft, Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 10.2–12.8s (2.6s):** Second observed gameplay-to-title transition, with score 8. The screenshots establish a death/restart lifecycle change, but not its direct cause.
  - Screenshots: [10.2s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000204.jpg), [12.8s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000256.jpg); actions: idle ×2, ArrowDown, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 16.4–20.0s (3.6s):** Gameplay ended; title/restart screen shows score 15. Subsequent no-input and Space inputs did not visibly restart the game by 17.8s.
  - Screenshots: [16.4s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000328.jpg), [17.8s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000356.jpg), [20.0s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000400.jpg); actions: idle ×3, Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 24.4–100.1s (75.7s):** Another gameplay-to-title transition; title shows score 29. Thereafter the screen remains unchanged through the episode end despite further inputs.
  - Screenshots: [24.4s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000488.jpg), [25.8s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000516.jpg), [27.2s](../episodes/v2021-20261220_063304-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000544.jpg); actions: ArrowUp ×2, ArrowRight, idle ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay progressed in several short runs, reaching score 29, with repeated deaths returning to the title/restart screen. The final run ended by 24.4s; the remaining roughly 76 seconds show the unchanged restart screen. Repeated empty-input chunks and directional inputs did not visibly restart play. Latency metrics are the supplied deterministic strategic LLM values (8 responses, mean 7.71194842299883s, p95/max 17.34229260898428s); no request failures or script execution failures were reported. Missing requested keys are reported with actual physical input confirmed, so they indicate a request/feedback discrepancy rather than proof that no input occurred.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: execution 777d0d91503b44049faf1acb0aa1e9d6 falls outside the problem interval

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `line_dodge_return_left`: ArrowLeft for 200ms; ArrowRight for 200ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 4.40895365603501s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.80869336205069s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.209528714010958s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.809510657039937s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.20954986603465s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.610365501022898s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.010207609040663s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.607927569013555s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.409987927007023s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.809835185005795s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.011014714022167s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 26.408019075053744s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.808815486030653s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.008801184012555s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.40806310303742s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.808573025045916s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.0085214030114s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.40905959904194s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.808317731018178s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.00767370703397s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.40793872001814s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.80784821603447s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist

Duration: 100.29s; visual review: `complete`.

### Trace metrics

Strategic LLM: 4 requests; 4 responses; latency mean/p95/max = 19.150761450262507/26.60716908297036/26.60716908297036 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~7.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~27.3s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~64.6s, death_or_restart ~27.3s, start_screen ~7.0s.
- **Trace candidates for visual confirmation:** 4 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 19.150761450262507; p95 26.60716908297036; max 26.60716908297036 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 1.4–8.4s (7.0s):** The title screen remained visible through the first two samples; gameplay only appears by 8.4 s. Inputs in the interval did not start the game, and the later launch is visible by the next screenshot.
  - Screenshots: [1.4s](../episodes/v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000028.jpg), [4.2s](../episodes/v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000084.jpg), [8.4s](../episodes/v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000168.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, idle.
  - Cause (unknown): not established.
- **death_or_restart 73.0–100.3s (27.3s):** The game transitions to its result/title screen with “Congratulations, you earned $370” by 84 s; the screen persists through the final sample. This is a completed-result lifecycle screen, not an observed restart.
  - Screenshots: [73.0s](../episodes/v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001460.jpg), [76.4s](../episodes/v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001528.jpg), [79.2s](../episodes/v2021-20261220_063304-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001584.jpg); actions: ArrowUp+d, d, ArrowDown+s, d + left mouse, a + left mouse.
  - Cause (unknown): not established.

### Visual summary

The episode began on the title screen, then entered active gameplay and earned $370. Repeated left-button actions coincided with a period of no visible score change through the 15.8 s sample, but later gameplay showed score progress. Gameplay ended by 84 s and the result screen persisted. Deterministic metrics: strategic LLM latency mean 19.150761450262507 s, p95 26.60716908297036 s, max 26.60716908297036 s; no request failures or script execution failures. Requested-versus-observed discrepancies include missing ArrowUp on 663c206b130047c1b28298ed9c7e76d6 and dd1756616c10436aa23263240cd8a0a8; missing ArrowLeft on d28a1ffbfe1748dea460a1af74d8eb5e; and missing left button on a358bc9a8c464eb1a59a86825e45a6e5, d576e07117264e4bb130d839211fede4, dfc9f275021042269e88d19093caa4c7, ebd3342fec2e46b3be15241f5f5f4430, e27996c739af4408a18f529a12dc97a0, and 9fea77f8dc064d23ad236a88f7b3800e. Actual physical input was confirmed for these discrepancy records; they do not establish why score remained unchanged.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: cited screenshots do not overlap the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `evade-left-fire-right`: a+left at (0.88, 0.30) for 900ms; selected by the CPU 2 time(s).
- `diagonal-evasion-fire-east`: w+a+left at (0.75, 0.45) for 900ms; selected by the CPU 2 time(s).
- `leave-edge-fire-upper-right`: d+s+left at (0.75, 0.15) for 900ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 1.617536948993802s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 2.0182600239641033s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.4213130719726905s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.8337563879904337s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.2534121239441447s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.102693630964495s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.501646552991588s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.90226913895458s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.319739491969813s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.736435030994471s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2021-20261220_063304-gcastarter_r04_02_off_line

Duration: 100.11s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 8.116774985857774/20.02092708897544/20.02092708897544 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=22.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~2.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~81.5s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~15.8s, death_or_restart ~81.5s, start_screen ~2.2s.
- **Trace candidates for visual confirmation:** 12 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 8.116774985857774; p95 20.02092708897544; max 20.02092708897544 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 22.

### Detected problems

- **start_screen 0.6–2.8s (2.2s):** Initial title screen prompts Space to start; a confirmed Space input follows before gameplay begins.
  - Screenshots: [0.6s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000012.jpg), [2.8s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000056.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 4.6–5.8s (1.2s):** Title/restart screen appears after active gameplay, with score 12; the requested held Space action was not reflected in observed held keys, though physical input was confirmed.
  - Screenshots: [4.6s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000092.jpg), [5.8s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000116.jpg); actions: ArrowLeft, Space.
  - Cause (unknown): not established.
- **death_or_restart 10.0–12.2s (2.2s):** A second title/restart screen appears after gameplay; subsequent gameplay resumes by the next sample. Score changes from 8 at restart to 11 after resumption.
  - Screenshots: [10.0s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000200.jpg), [12.2s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000244.jpg); actions: idle ×2, ArrowDown.
  - Cause (unknown): not established.
- **death_or_restart 16.0–19.2s (3.2s):** Title/restart state is visible at 19.2 after active play; score 15 on title and gameplay resumes by 19.2 sample with displayed score 6. Several no-input gaps occur during this period, but screenshots show restart state rather than active play at the later sample.
  - Screenshots: [16.0s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000320.jpg), [17.2s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000344.jpg), [19.2s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000384.jpg); actions: ArrowRight, idle ×3, Space.
  - Cause (unknown): not established.
- **death_or_restart 25.2–100.1s (74.9s):** Title/restart screen is visible at 25.2 and 26.6 with score 29; action execution is present but no restart occurs. Later screenshots remain on this same screen through episode end.
  - Screenshots: [25.2s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000504.jpg), [26.6s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000532.jpg), [27.8s](../episodes/v2021-20261220_063304-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000556.jpg); actions: idle ×4, ArrowDown.
  - Cause (unknown): not established.

### Visual summary

Active play repeatedly transitions to the title/restart screen. After the last visible restart at 25.2 s, the game remains on that screen through the 100.1 s episode end, despite later requested directional inputs. Deterministic metrics report 7/7 strategic responses, no failures/timeouts, mean latency 8.12 s and p95/max 20.02 s. Requested-vs-observed discrepancies include missing requested keys while actual input was confirmed; these establish discrepancy, not why the game remained at restart.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `off-line-short-dodge-return`: ArrowLeft for 100ms; ArrowRight for 100ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 4.411327023000922s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.811987482011318s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.212513639009558s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.811473678040784s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.2122387260315s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.612517298024613s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.011212458019145s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.609553440997843s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.41180338599952s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.810884641017765s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.01115109003149s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 26.410470742033795s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.810124221025035s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.009463861002587s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.410210061003454s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.810219729028177s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.010793435038067s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.410746566019952s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.80964486801531s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.01201635901816s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.409322301042266s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.80972326302435s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist

Duration: 100.31s; visual review: `complete`.

### Trace metrics

Strategic LLM: 6 requests; 6 responses; latency mean/p95/max = 10.290752629506946/15.496664550970308/15.496664550970308 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~29.9s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~64.8s, death_or_restart ~29.9s, start_screen ~5.0s.
- **Trace candidates for visual confirmation:** 5 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 10.290752629506946; p95 15.496664550970308; max 15.496664550970308 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.6–5.6s (5.0s):** Title/instructions screen remained visible through these samples before gameplay began. Early requested inputs included movement/fire, but no visible transition occurred by the next sample; button/key discrepancies are reported for some executions, though physical input was confirmed.
  - Screenshots: [0.6s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg), [3.4s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000068.jpg), [5.6s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000112.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, idle.
  - Cause (unknown): not established.
- **death_or_restart 70.4–100.3s (29.9s):** The post-game congratulations/title screen with earned $390 is visible and persists through the end; this is a lifecycle screen following active gameplay, not the initial start screen.
  - Screenshots: [70.4s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001408.jpg), [74.0s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001480.jpg), [77.0s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001540.jpg); actions: w + left mouse, left mouse, ArrowRight+s ×2, ArrowDown+a.
  - Cause (confirmed): not established.
- **no_input_active_gameplay 5.6–7.6s (2.0s):** Trace marks a no-input interval requiring visual review. Available nearby samples show active gameplay by 5.6 and active gameplay thereafter; score remained 0 in this early period. No evidence establishes whether the gap was intentional waiting.
  - Screenshots: [5.6s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000112.jpg), [3.4s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000068.jpg), [10.8s](../episodes/v2021-20261220_063304-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000216.jpg); actions: ArrowUp ×2, ArrowLeft ×2, left mouse ×12, idle, d + left mouse ×2, w + left mouse ×2, ArrowRight+ArrowUp, ArrowLeft+a.
  - Cause (unknown): not established.

### Visual summary

Gameplay began after an initial title-screen period. Score advanced from 0 to $390, with several score plateaus, and play ended on the congratulations screen. A long no-input tail starts while gameplay was active but spans the transition to the post-game screen; the trace does not establish intent. Deterministic strategic latency was mean 10.290752629506946s, p95/max 15.496664550970308s (6 requests, 6 responses, no failures). Script validation/execution failures were zero. Physical input was confirmed despite reported discrepancies: missing ArrowUp for cd29c46def424c358da0a5efea9d132f and missing left button for cited repeated actions.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `evade-left-fire-right`: a+left at (0.85, 0.30) for 800ms; selected by the CPU 2 time(s).
- `diagonal-evade-fire-center`: a+w+left at (0.65, 0.50) for 900ms; selected by the CPU 2 time(s).
- `drop-down-fire-across`: s+left at (0.65, 0.15) for 900ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 0.8222865699790418s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.2018090090132318s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.6039863370242529s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.0177681610221043s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.4360587170231156s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.267277574981563s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.6690151980146766s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.067892071034294s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.484401585010346s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.899711206031498s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2021-20261220_063304-gcastarter_r05_02_off_line

Duration: 100.22s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 6.290558475760918/11.80636272096308/11.80636272096308 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=19.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~2.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~82.6s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~11.2s, death_or_restart ~82.6s, start_screen ~2.0s.
- **Trace candidates for visual confirmation:** 17 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 6.290558475760918; p95 11.80636272096308; max 11.80636272096308 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 19.

### Detected problems

- **start_screen 4.4–6.4s (2.0s):** Episode begins on the OFF LINE title/instructions screen; the initial Space input does not start visible gameplay until the next sample.
  - Screenshots: [4.4s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000088.jpg), [6.4s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000128.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 9.2–11.2s (2.0s):** Gameplay ends and the title/restart screen appears between samples; the prior sample shows active play and the later sample shows score 12 on the restart screen.
  - Screenshots: [9.2s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000184.jpg), [11.2s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000224.jpg); actions: ArrowUp, ArrowDown+ArrowLeft, ArrowRight+ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 19.6–100.2s (80.6s):** Second run ends and title/restart screen appears between samples; score/highscore is 15.
  - Screenshots: [19.6s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000392.jpg), [20.8s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000416.jpg), [22.0s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000440.jpg); actions: ArrowRight, idle ×3, ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 14.0–16.0s (2.0s):** A no-input span overlaps active gameplay: score falls to 0 by the next gameplay sample. It may be intentional waiting, but the screenshots do not establish intent.
  - Screenshots: [14.2s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000284.jpg), [16.4s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000328.jpg), [13.0s](../episodes/v2021-20261220_063304-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000260.jpg); actions: Space ×3, ArrowUp ×2, ArrowDown+ArrowLeft ×2, ArrowRight+ArrowUp, ArrowRight+Space, ArrowLeft, idle ×6, ArrowDown ×2, ArrowDown+ArrowRight ×2, ArrowLeft+ArrowUp, ArrowRight.
  - Cause (unknown): not established.

### Visual summary

Two gameplay runs ended on their title/restart screens (scores 12 and 15). The second restart screen persisted for most of the episode. Score reached 15, but the later repeated directional inputs and waiting occurred while the restart screen was visible. Several requested actions had missing keys per deterministic discrepancy metrics despite actual input confirmation; these metrics are not treated as proof of why gameplay ended. Strategic LLM latency: mean 6.2906 s, p95 11.8064 s, max 11.8064 s.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 8.212380431010388s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 8.611432744015474s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 9.010868887999095s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 13.611539527017158s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 19.010418838006444s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 19.41209845402045s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 19.81100680702366s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 21.01179288100684s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.41013934003422s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.81079994200263s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 23.0104727059952s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.411198451009113s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.811604777001776s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 25.010121270024683s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.410999180050567s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 25.81121560902102s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.01079471700359s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 27.41059085703455s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.810950084007345s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
