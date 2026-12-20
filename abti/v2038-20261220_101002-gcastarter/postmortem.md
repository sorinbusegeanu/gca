# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist

Duration: 101.35s; visual review: `complete`.

### Trace metrics

Strategic LLM: 12 requests; 11 responses; latency mean/p95/max = 5.1801734576478005/7.977792910009157/7.977792910009157 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=113.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~3.0s across 2 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~95.4s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 3 input-free; 11 repeated-action windows.
- **Strategic LLM latency:** mean 5.1801734576478005; p95 7.977792910009157; max 7.977792910009157 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 113.

### Detected problems

- **start_screen 0.2–6.0s (5.8s):** Title/instruction screen with Play button; the initial left-click did not start play until later input.
  - Screenshots: [0.2s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [6.0s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000120.jpg); actions: left mouse ×2, idle, a + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 43.8–45.0s (1.2s):** Trace shows no physical input during active gameplay. This may be intentional waiting; the sampled score subsequently increases from 380 to 410, so this interval is not evidence of stalled gameplay.
  - Screenshots: [43.6s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000872.jpg), [48.0s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000960.jpg), [39.6s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000792.jpg); actions: left mouse ×8, w + left mouse ×10, a + left mouse ×4, s + left mouse ×6, idle ×2.
  - Cause (unknown): not established.
- **no_input_active_gameplay 99.6–101.4s (1.8s):** No physical input after the final observed actions while the last screenshot still shows active gameplay; likely intentional episode termination/wait rather than a gameplay failure.
  - Screenshots: [99.8s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg), [95.2s](../episodes/v2038-20261220_101002-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001904.jpg); actions: w + left mouse ×4, ArrowLeft+s ×2, d + left mouse ×2, ArrowRight+s ×2, a+s ×2, left mouse, s + left mouse ×2.
  - Cause (likely): not established.

### Visual summary

The episode begins on the title screen, transitions into active play, and accumulates score while repeatedly firing and moving. Score plateaus occur but sampled screenshots also show player movement, so they are not evidence that all repeated actions had no effect. A score/life reset around 57–61 seconds is consistent with death/restart. Deterministic trace metrics report 12 strategic requests, 11 responses, one unanswered request, and latency mean 5.1801734576478005 s, p95/max 7.977792910009157 s. Script validation and execution failures are zero. Numerous requested key/button signatures differ from observed held inputs, but physical input is confirmed; no individual discrepancy is proven to cause the observed score plateaus or reset.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 13; registered: 13; rejected: 0.
- `aim-right-fire`: left at (0.90, 0.50) for 200ms; selected by the CPU 6 time(s).
- `aim-up-fire`: left at (0.50, 0.10) for 200ms; selected by the CPU 6 time(s).
- `aim-down-fire`: left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `aim-left-fire`: left at (0.10, 0.50) for 200ms; selected by the CPU 3 time(s).
- `d-aim-right-fire`: d+left at (0.90, 0.50) for 200ms; selected by the CPU 6 time(s).
- `a-aim-left-fire`: a+left at (0.10, 0.50) for 200ms; selected by the CPU 6 time(s).
- `w-aim-up-fire`: w+left at (0.50, 0.10) for 200ms; selected by the CPU 6 time(s).
- `s-aim-down-fire`: s+left at (0.50, 0.90) for 200ms; selected by the CPU 3 time(s).
- `w-aim-diagonal-right-fire`: w+left at (0.80, 0.20) for 200ms; selected by the CPU 3 time(s).
- `d-aim-diagonal-up-fire`: d+left at (0.80, 0.20) for 200ms; selected by the CPU 3 time(s).
- `w-aim-diagonal-left-fire`: w+left at (0.20, 0.20) for 200ms; selected by the CPU 30 time(s).
- `s-aim-diagonal-right-fire`: s+left at (0.80, 0.80) for 200ms; selected by the CPU 6 time(s).
- `a-aim-diagonal-up-fire`: a+left at (0.20, 0.20) for 200ms; selected by the CPU 24 time(s).

### Requested versus executed inputs

- At 1.6111874600173905s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 3.811232659034431s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 4.61658772098599s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 6.2186382680083625s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 7.405423943011556s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 8.206151219026651s: missing keys ['ArrowLeft', 'a'], missing buttons [], wheel mismatch=False.
- At 9.024122308008373s: missing keys ['ArrowRight', 'd'], missing buttons [], wheel mismatch=False.
- At 10.661360958009027s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 11.87192500999663s: missing keys ['d'], missing buttons [], wheel mismatch=False.
- At 12.673971888027154s: missing keys ['d', 's'], missing buttons [], wheel mismatch=False.
- At 13.488714278035332s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 14.70450231601717s: missing keys ['a', 'w'], missing buttons [], wheel mismatch=False.
- At 15.498670873988885s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 16.09934220201103s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 16.6947835169849s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 17.30454462399939s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.896414622024167s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 18.49352426803671s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.094500015024096s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.6975490039913s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 20.29718477302231s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 21.29249019001145s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 21.88805280800443s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 22.70798377902247s: missing keys ['ArrowDown', 'a'], missing buttons [], wheel mismatch=False.
- At 23.518408506002743s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 24.748279621009715s: missing keys ['d', 'w'], missing buttons [], wheel mismatch=False.
- At 25.56628033402376s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 26.372006023011636s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 27.583668156003114s: missing keys ['s'], missing buttons [], wheel mismatch=False.
- At 28.405828476010356s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 28.98323731502751s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 29.582532895030454s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 30.181477517005987s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 30.776710297039244s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 31.37812687898986s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 31.98263627901906s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 32.57729384698905s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 33.18221573100891s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 33.78589383699s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 34.37995021400275s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 35.57265496003674s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 36.37490247399546s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.20746225299081s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 38.83115173201077s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 40.08340069203405s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 40.66453793103574s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 41.26020568801323s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 41.8670169209945s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 42.85463997599436s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 45.303474574000575s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 46.949997171992436s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 47.53049839101732s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 48.12798556801863s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 48.7327638270217s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 49.72042505303398s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 50.94446491601411s: missing keys ['ArrowRight', 'a'], missing buttons [], wheel mismatch=False.
- At 52.15381437900942s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.36350052204216s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 54.56308429100318s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 55.16173898399575s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 55.76017399400007s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 56.75474267103709s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 57.554511063033715s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 58.38034759799484s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 59.231455739995s: missing keys ['ArrowUp', 'w'], missing buttons [], wheel mismatch=False.
- At 60.05948117398657s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 60.85380979604088s: missing keys ['ArrowDown', 'd'], missing buttons [], wheel mismatch=False.
- At 61.877657740027644s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 62.4724739480298s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 63.07402009400539s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 64.06946596800117s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 64.6700559760211s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 65.28213367803255s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 66.10091648699017s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 66.92695191502571s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.72949246002827s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 68.51842961803777s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.12719060701784s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 69.73064876702847s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 70.7237638339866s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 71.51691073400434s: missing keys ['w'], missing buttons [], wheel mismatch=False.
- At 72.3288207789883s: missing keys ['ArrowDown', 'w'], missing buttons [], wheel mismatch=False.
- At 73.56572389602661s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 74.3809205199941s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 75.17918151000049s: missing keys ['a'], missing buttons [], wheel mismatch=False.
- At 75.95863073103828s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 76.55714525200892s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 77.15820447099395s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 78.1510550500243s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 79.38330144103384s: missing keys ['s'], missing buttons ['left'], wheel mismatch=False.
- At 80.17649373604218s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 80.79055439803051s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 82.01877602603054s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 82.83047789800912s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 83.429514301999s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 84.029927200987s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 85.01874558802228s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 85.8182654689881s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 86.64356226602104s: missing keys ['a'], missing buttons ['left'], wheel mismatch=False.
- At 87.44780353101669s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 88.67588565603364s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 89.49054032500135s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 90.08019932400202s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 90.67346917302348s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 91.2789829139947s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 93.49007510003867s: missing keys ['ArrowLeft', 'd'], missing buttons [], wheel mismatch=False.
- At 94.30091984802857s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 95.12472025502939s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 95.93448449199786s: missing keys ['ArrowLeft', 's'], missing buttons [], wheel mismatch=False.
- At 96.71365014801268s: missing keys ['d'], missing buttons ['left'], wheel mismatch=False.
- At 97.31104357499862s: missing keys ['w'], missing buttons ['left'], wheel mismatch=False.
- At 97.91249208699446s: missing keys ['ArrowRight', 's'], missing buttons [], wheel mismatch=False.
- At 99.10480223799823s: missing keys ['a', 's'], missing buttons [], wheel mismatch=False.

## off_line — v2038-20261220_101002-gcastarter_r01_02_off_line

Duration: 100.23s; visual review: `complete`.

### Trace metrics

Strategic LLM: 14 requests; 13 responses; latency mean/p95/max = 2.8459070811558584/3.050426639034413/3.050426639034413 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=99.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~22.8s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~73.0s, death_or_restart ~22.8s, start_screen ~4.2s.
- **Trace candidates for visual confirmation:** 6 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 2.8459070811558584; p95 3.050426639034413; max 3.050426639034413 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 99.

### Detected problems

- **start_screen 0.2–4.4s (4.2s):** Initial title screen displayed. A confirmed Space press followed, and gameplay was active by the next sample.
  - Screenshots: [0.2s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.4s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000088.jpg); actions: idle ×2, ArrowDown+ArrowLeft ×2, ArrowUp+Space.
  - Cause (confirmed): Initial start/title state; Space was physically confirmed after this sample..
- **death_or_restart 42.6–51.8s (9.2s):** Title/restart screen persisted across samples; despite some inputs, the screen remained a lifecycle screen until active gameplay appeared at 51.8 s.
  - Screenshots: [42.6s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000852.jpg), [47.4s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000948.jpg), [51.8s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001036.jpg); actions: idle, ArrowRight, ArrowRight+ArrowUp, ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 56.0–64.8s (8.8s):** Title/restart screen at 56.0 s; next sample shows gameplay. Empty-input actions during the interval do not visibly demonstrate an attempted restart.
  - Screenshots: [56.0s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001120.jpg), [60.2s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001204.jpg), [64.8s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001296.jpg); actions: idle, ArrowLeft+Space, ArrowDown+ArrowLeft, ArrowLeft+ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 73.8–78.2s (4.4s):** Title/restart screen after active gameplay; later gameplay resumes by 78.2 s.
  - Screenshots: [73.8s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001476.jpg), [78.2s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001564.jpg); actions: idle, Space, ArrowUp, ArrowRight+ArrowUp ×2.
  - Cause (unknown): not established.
- **death_or_restart 99.8–100.2s (0.4s):** Final sample is a title/restart screen after gameplay; score 18, highscore 41.
  - Screenshots: [99.8s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001996.jpg); actions: none recorded.
  - Cause (unknown): not established.
- **no_input_active_gameplay 11.2–12.2s (1.0s):** Trace marks an input-free interval requiring visual review. Gameplay is visible at the bounding samples and the score rose from 18 to 24; this may be intentional waiting/passive scoring rather than a control failure.
  - Screenshots: [13.2s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000264.jpg), [8.8s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000176.jpg), [17.2s](../episodes/v2038-20261220_101002-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000344.jpg); actions: ArrowRight, ArrowDown+Space ×4, ArrowDown ×2, Space ×2, idle ×4, ArrowRight+ArrowUp ×2, ArrowLeft+ArrowUp ×2, ArrowUp ×3, ArrowLeft+Space ×4, ArrowLeft ×4, ArrowDown+ArrowRight ×2.
  - Cause (unknown): not established.

### Visual summary

The run begins on the OFF LINE start screen, then repeatedly cycles between active gameplay and title/restart screens. Gameplay score and player state often change, including during repeated or input-free periods, so those periods are not treated as no-result merely because outcomes are negative or intermittent. Empty-input repetitions are directly established at the start; later repeated ArrowLeft gameplay shows changing score/lifecycle and is not a no-visible-result problem. Deterministic trace reports 14 strategic requests, 13 responses, one unanswered request, mean latency 2.846 s, p95/max 3.050 s; no script validation or execution failures. The supplied requested-versus-observed discrepancies show requested keys missing in some executions despite actual input being confirmed; those metrics alone do not establish gameplay cause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: duration does not match start/end
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 1.213603672978934s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.013717187975999s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 2.8128072129911743s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 5.412506691995077s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 6.2122185889747925s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 7.013189691002481s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 7.818884482025169s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.415668935980648s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.213804539991543s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 10.812238103011623s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 12.21226547198603s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 13.011957834998611s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 13.612910697993357s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 15.618753975024447s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 16.416515549004544s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 17.0118882409879s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 17.611933425010648s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 18.21459078497719s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 20.212385154969525s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.01365757797612s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 21.816914204973727s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 22.61858186800964s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 24.611302467994392s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 25.412225439969916s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 26.211887944024056s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 28.417033842997625s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 29.216161590011325s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.015255803009495s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 30.813487625971902s: missing keys ['ArrowUp', 'Space'], missing buttons [], wheel mismatch=False.
- At 31.41271708800923s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.615124782023486s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.21081286697881s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 33.81111307797255s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 34.61172255198471s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 35.41721695801243s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.21508122497471s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 37.01408470998285s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 37.219612822984345s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.810263696999755s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 39.4102045299951s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 40.21047680499032s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 41.010661003005225s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 41.81484334898414s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 43.813350085983984s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 44.615676092973445s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 45.210268847993575s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 45.809650896000676s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 47.21459379297448s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.21285876299953s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.01424045098247s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 50.8128541209735s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 51.6153708989732s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.211756526026875s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.81116194202332s: missing keys ['ArrowDown', 'Space'], missing buttons [], wheel mismatch=False.
- At 53.610798840003554s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.410366647993214s: missing keys ['ArrowLeft', 'Space'], missing buttons [], wheel mismatch=False.
- At 55.214131045970134s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 57.21524477598723s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 58.01387220498873s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.61286639497848s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 59.210257344006095s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.01084257999901s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 63.81357196602039s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.61641548498301s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.41352777200518s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 66.2093629189767s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.2125405370025s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 69.20954887900734s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.01079477299936s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 70.81323158298619s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 71.61553518101573s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 72.41465621301904s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 73.01362034701742s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.00934224901721s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.80946791399037s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 76.60914654796943s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 77.20972195500508s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.01335167698562s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.81243376998464s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 79.61086544999853s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.20988449198194s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.80928964802297s: missing keys ['ArrowDown', 'ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 81.60890351602575s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 82.61238593800226s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 85.01200479600811s: missing keys ['ArrowRight', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.61681358498754s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 86.41217480401974s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.40871394099668s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 89.20809424400795s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 90.00945085700369s: missing keys ['ArrowLeft', 'ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.81043903902173s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 91.61058715102263s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 94.40800749202026s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.00861405400792s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 95.8085102699697s: missing keys ['ArrowDown', 'ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.60801888699643s: missing keys ['ArrowRight', 'Space'], missing buttons [], wheel mismatch=False.
- At 97.40833798696985s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 98.21517421200406s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 99.01369265798712s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
