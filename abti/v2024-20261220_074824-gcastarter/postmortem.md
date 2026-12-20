# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2024-20261220_074824-gcastarter_r01_01_asteroid_capitalist

Duration: 101.32s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 1 responses; latency mean/p95/max = 29.273146218969487/29.273146218969487/29.273146218969487 s; failed=2, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~22.3s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~74.0s, death_or_restart ~22.3s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 6 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 29.273146218969487; p95 29.273146218969487; max 29.273146218969487 seconds.
- **Strategic LLM response errors:** failed 2; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.2–5.0s (4.8s):** Title screen persisted while inputs were issued; the requested left-click signature did not include the displayed Play button coordinates, and ArrowUp was absent from confirmed held keys in the discrepancy trace.
  - Screenshots: [0.2s](../episodes/v2024-20261220_074824-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [2.4s](../episodes/v2024-20261220_074824-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000048.jpg), [5.0s](../episodes/v2024-20261220_074824-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000100.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, idle.
  - Cause (unknown): not established.
- **death_or_restart 79.0–101.3s (22.3s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [79.0s](../episodes/v2024-20261220_074824-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001580.jpg), [99.8s](../episodes/v2024-20261220_074824-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg); actions: ArrowRight+w, left mouse ×2, ArrowLeft+a, d + left mouse.
  - Cause (unknown): not established.

### Visual summary

Gameplay started after the title screen remained visible across early inputs. Score advanced to 490 and the episode ended on a completion screen. Repeated left-button gameplay actions had intermittent score gains; avoid treating the full repeated-action run as ineffective. The deterministic strategic trace records 3 requests, 1 response, 2 failures, and one response latency of 29.273146218969487 seconds. Script execution had no validation or execution failures; listed requested/executed key/button discrepancies all report actual input confirmed. The long no-input interval follows the completion screen sample and cannot be confidently characterized as active-play inactivity.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `push-fire-right-600`: d+left at (0.75, 0.50) for 300ms; d+left at (0.75, 0.50) for 300ms; selected by the CPU 0 time(s).
- `hover-fire-center-500`: left at (0.50, 0.50) for 500ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 0.4305564509704709s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 0.8336985069909133s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.2357041299692355s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 1.6503513249917887s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.0689237879705615s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.6898196769761853s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.083483800990507s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 3.4845176200033166s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.900814801978413s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.315900428977329s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2024-20261220_074824-gcastarter_r01_02_off_line

Duration: 100.15s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 2 responses; latency mean/p95/max = 23.370576819987036/24.182740615971852/24.182740615971852 s; failed=1, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=68.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~56.8s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~38.6s, death_or_restart ~56.8s, start_screen ~4.6s.
- **Trace candidates for visual confirmation:** 27 input-free; 10 repeated-action windows.
- **Strategic LLM latency:** mean 23.370576819987036; p95 24.182740615971852; max 24.182740615971852 seconds.
- **Strategic LLM response errors:** failed 1; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 68.

### Detected problems

- **start_screen 0.2–4.8s (4.6s):** Episode begins on the OFF LINE title/start screen. Space was requested and physically confirmed, but this sample still shows the prompt; active gameplay is not visible until the later gameplay sample.
  - Screenshots: [0.2s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.8s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000096.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, ArrowUp, ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 4.8–42.2s (37.4s):** Title/restart screen persists across samples while gameplay-control inputs are attempted; no active play is visible. At 4.8s, Space was requested but the confirmed physical-input observation had no held keys. Later movement inputs were confirmed. The screenshot evidence establishes the restart screen, but not why the game remained there.
  - Screenshots: [4.8s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000096.jpg), [9.8s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000196.jpg), [15.0s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000300.jpg); actions: Space, ArrowUp, ArrowDown+ArrowLeft, ArrowLeft+ArrowUp, ArrowDown.
  - Cause (unknown): not established.
- **death_or_restart 47.0–66.4s (19.4s):** Gameplay is visible at 42.2s, but the next sample at 47.0s is back on the title/restart screen with score 4 (previous gameplay score 15). This brackets a death/restart transition; exact transition time is not sampled.
  - Screenshots: [47.0s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000940.jpg), [50.4s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001008.jpg), [54.0s](../episodes/v2024-20261220_074824-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001080.jpg); actions: ArrowUp ×2, ArrowRight, idle, ArrowDown.
  - Cause (unknown): not established.

### Visual summary

Observed the initial title screen, two later title/restart stretches, and gameplay samples at 42.2s and 66.4s onward. Screenshot sequence supports a gameplay-to-restart transition between 42.2s and 47.0s, but does not establish its cause. The long title-screen stretches are not active gameplay, so empty-input calls there are not labeled as no-input gameplay. Deterministic metrics report strategic LLM latency mean 23.370576819987036s and p95/max 24.182740615971852s, with one HTTP 502 failure. They also report 0 script-validation/execution failures and numerous requested/executed discrepancies; confirmed physical input is separately reported for the cited actions.

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `recover-restart-vertical`: Space for 100ms; ArrowUp for 200ms; selected by the CPU 2 time(s).
- `line-hold-up-1000ms`: ArrowUp for 1000ms; selected by the CPU 2 time(s).
- `line-hold-down-1000ms`: ArrowDown for 1000ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 4.017088349035475s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.417028644995298s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.814666138030589s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.415748400031589s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 14.815368333016522s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.216768398997374s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 15.616642020002473s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.816208580043167s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.21623148000799s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 17.616148152039386s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 18.815669116040226s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 19.215562604018487s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 19.61711595801171s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 20.81495204899693s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.215389599034097s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.615812740987167s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 22.81566981598735s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.21564023802057s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.614723906037398s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.215384526993148s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.615286461019423s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.81594949902501s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.215434901008848s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 29.61566650401801s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.816351734043565s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.21472550899489s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.61479998601135s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.81401321303565s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 33.21367027703673s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.61338813602924s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 34.813384953013156s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.21312961098738s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 35.613851684029214s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.8148374670418s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 47.01627913501579s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.41564559401013s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 48.61591337999562s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 49.01496252301149s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.41471763100708s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.61557487404207s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 51.01511040999321s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.41457746800734s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.61556874203961s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 53.01375209901016s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.41435799503233s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.61500080500264s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 55.01469136204105s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.41502744099125s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.0147324980353s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.41749844799051s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.615947791025974s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 61.01673730101902s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.414078728004824s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 62.61502135102637s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 63.01520419202279s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.41969725501258s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.21502889599651s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 67.41539932403248s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 72.01805148401763s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 76.81463308102684s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.21522135299165s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.01397224399261s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 82.01482776802732s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 86.21372233598959s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 91.413944275002s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.81334299402079s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.21313150401693s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.01446397200925s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
