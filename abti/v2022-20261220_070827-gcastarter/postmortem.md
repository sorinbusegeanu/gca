# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist

Duration: 100.30s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 13.818759823380969/18.32056957995519/18.32056957995519 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~16.7s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~5.4s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~76.6s, death_or_restart ~16.7s, start_screen ~5.0s.
- **Trace candidates for visual confirmation:** 7 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 13.818759823380969; p95 18.32056957995519; max 18.32056957995519 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 2.0–7.0s (5.0s):** Episode begins on the title/instructions screen before gameplay; action at 1.80s did not leave it. No input during 0–1.80s is consistent with waiting/latency before the first action, not active gameplay.
  - Screenshots: [2.0s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000040.jpg), [4.8s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000096.jpg), [7.0s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000140.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, idle.
  - Cause (unknown): not established.
- **death_or_restart 83.6–100.3s (16.7s):** By 83.6s gameplay has ended and the completed-game/title screen displays earnings of 370. The no-input interval afterward is on this lifecycle screen, not active gameplay.
  - Screenshots: [83.6s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001672.jpg), [94.8s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001896.jpg); actions: a + left mouse ×3, a+w + left mouse, d + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 77.2–82.6s (5.4s):** No confirmed input while active play is visible at the adjacent samples; score was already 370 and remains unchanged in the next supplied active screenshot. This may be intentional waiting; no evidence establishes intent or harm.
  - Screenshots: [83.6s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001672.jpg), [75.4s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001508.jpg); actions: left mouse ×5, d + left mouse ×2, a + left mouse ×4, s + left mouse, w + left mouse, ArrowLeft+a, ArrowRight+ArrowUp, a+w, a+w + left mouse.
  - Cause (unknown): not established.
- **other 0.0–100.3s (100.3s):** Deterministic metrics: 5/5 strategic requests returned without errors; mean latency 13.818759823380969s, p95 18.32056957995519s, max 18.32056957995519s. Ten requested-vs-observed discrepancies are reported, all with actual_input_confirmed=true; omitted keys/buttons are not evidence that no physical input occurred. The supplied screenshot/action excerpts do not show visual results for the entire episode, so no further causation can be confirmed.
  - Screenshots: [2.0s](../episodes/v2022-20261220_070827-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000040.jpg); actions: ArrowUp ×2, ArrowLeft ×2, left mouse ×6.
  - Cause (unknown): not established.

### Visual summary

Gameplay begins after a title-screen delay, then earns score steadily to 370 while losing nearly all lives. At 83.6s the completed-game title screen appears and persists through 94.8s. Scores and visible ship movement mean the long repeated-click sequence is not properly classified as no-result. Strategic latency and requested/executed discrepancies are reported exactly from deterministic metrics; the excerpts do not establish those as causes of the observed outcome.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `attack-upper-right-evasive`: w+d+left at (0.80, 0.25) for 800ms; selected by the CPU 4 time(s).
- `breakout-left-up-fire-right`: a+w+left at (0.80, 0.25) for 600ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 2.2180311490083113s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 2.619587097025942s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 3.018343720003031s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.4337300120387226s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.849448918015696s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.684240455040708s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 5.085388187028002s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.483504638017621s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.901509325020015s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.303188614023384s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_070827-gcastarter_r01_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 7.109701468012645/11.254474359040614/11.254474359040614 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=91.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~19.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~70.5s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~9.6s, death_or_restart ~70.5s, start_screen ~19.4s.
- **Trace candidates for visual confirmation:** 40 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 7.109701468012645; p95 11.254474359040614; max 11.254474359040614 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 91.

### Detected problems

- **start_screen 0.6–20.0s (19.4s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.6s](../episodes/v2022-20261220_070827-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [5.4s](../episodes/v2022-20261220_070827-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000108.jpg), [10.2s](../episodes/v2022-20261220_070827-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000204.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 29.6–100.1s (70.5s):** Gameplay is visible at 20.0s and the title/restart screen at 29.6s, so a death or restart occurred within this bounded interval. Health was 11 at 20s and 8 at 25.2s. Repeated directional inputs and no-input chunks occurred, but visible gameplay changes mean these actions cannot be labelled as having no result.
  - Screenshots: [29.6s](../episodes/v2022-20261220_070827-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000592.jpg), [33.2s](../episodes/v2022-20261220_070827-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000664.jpg), [38.2s](../episodes/v2022-20261220_070827-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000764.jpg); actions: idle ×3, ArrowUp, ArrowDown.
  - Cause (unknown): not established.

### Visual summary

Gameplay was active only in the 20.0s and 25.2s samples; a restart screen is visible by 29.6s. The run then stayed on that restart screen through 99.8s despite extensive input and empty chunks. Sampled score rose early, so input repetition before restart cannot be considered result-free. Deterministic metrics show no strategic request failures; execution discrepancy data confirm actual input while listing requested keys missing on some executions, so requested signatures do not always match confirmed physical feedback.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution ba66f210648c44f8a8a6b51890b8adf5 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 4.410112654964905s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.810650431958493s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.2106288590002805s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.810281660989858s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.210177343979012s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.611088020959869s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.010446314001456s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.60922349797329s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 22.2097087840084s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 27.00948777695885s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.409249518008437s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.60854255297454s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.00929655600339s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 29.40954982797848s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.60867543896893s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.00898030900862s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.408118227962404s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 33.008986456959974s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 37.60954201500863s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 38.01055369095411s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.40894482895965s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 39.609635878005065s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 40.01020040496951s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 40.41113687999314s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.60835697397124s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 42.00922854698729s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 42.40845219697803s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 43.607776660996024s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.00784458598355s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 44.40888767200522s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 45.60916921199532s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 46.00899191695498s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 46.408392629004084s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.008536504989024s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.40835619397694s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.608041184954345s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.008938827959355s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.408365298004355s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 53.60803326696623s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 54.00857848796295s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.408211796951946s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 55.607934428961016s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 56.008922139997594s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.40845298697241s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.60821594396839s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 58.00841909198789s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.40853309398517s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 62.008428192988504s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.40699362795567s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.60739136696793s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.00764691398945s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.40792673599208s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 65.609339179995s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 66.0068802209571s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.40764430299168s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 67.60689870495116s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.00713370396988s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 68.40861255698837s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 69.60735372599447s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 70.00869739596965s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.40726226900006s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 74.0072530679754s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.40703845297685s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 75.60839024197776s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.00790973799303s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.40739630098687s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 77.60657035297481s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 78.00770800595637s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.40873412997462s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 79.60737686400535s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.0072868829593s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.40917113696923s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 81.60661955899559s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 82.00705253897468s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 82.40706875699107s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.00732328096638s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.40713546599727s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.60751820600126s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 88.00722278899048s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.40655413095374s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 89.60650070296833s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 90.00635202095145s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.40592576796189s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 91.60776458296459s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.00675667799078s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 92.40657430299325s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.60720229399158s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 94.00641557498602s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 94.40684783400502s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 98.00675577798393s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.4064597300021s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2022-20261220_070827-gcastarter_r02_01_asteroid_capitalist

Duration: 100.51s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 4 responses; latency mean/p95/max = 12.729551242751768/14.641137188009452/14.641137188009452 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~7.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.1s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~79.0s, death_or_restart ~13.1s, start_screen ~7.4s.
- **Trace candidates for visual confirmation:** 4 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 12.729551242751768; p95 14.641137188009452; max 14.641137188009452 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 1.0–8.4s (7.4s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [1.0s](../episodes/v2022-20261220_070827-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000020.jpg), [4.0s](../episodes/v2022-20261220_070827-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000080.jpg), [8.4s](../episodes/v2022-20261220_070827-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000168.jpg); actions: ArrowUp, ArrowLeft, left mouse ×3.
  - Cause (unknown): not established.
- **death_or_restart 87.4–100.5s (13.1s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [87.4s](../episodes/v2022-20261220_070827-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001748.jpg); actions: left mouse.
  - Cause (unknown): not established.

### Visual summary

The initial title screen persisted to 4.0s; active gameplay is visible by 8.4s. Gameplay then shows repeated score gains, so the repeated left-button action clusters cannot be classified as having no visible result. A short no-input interval occurred while still on the title screen. The final supplied screenshot is a post-game congratulations screen with score 570. Deterministic trace metrics: strategic LLM requests 5, responses 4, unanswered 1; response latency mean 12.729551242751768s, p95 14.641137188009452s, max 14.641137188009452s. Script validation/execution failures: 0. There are 10 requested-vs-observed discrepancies, all with actual input confirmed; the supplied opening-screen interval includes ArrowUp and left-button discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 9e712afd66734f98acae4789 cited

### LLM-generated scripts

Proposed: 2; registered: 2; rejected: 0.
- `capitalist-strafe-fire-right`: a+left at (0.85, 0.32) for 600ms; selected by the CPU 2 time(s).
- `capitalist-evade-down-fire-center`: s+a+left at (0.52, 0.55) for 500ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 1.224188200023491s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.6238448829972185s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0297072660177946s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.4610509240301326s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.870868672034703s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.7492980899987742s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.158239312004298s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.559491701016668s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.971665361023042s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.3923853560118005s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_070827-gcastarter_r02_02_off_line

Duration: 100.13s; visual review: `failed`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 7.464626919994771/16.178484411968384/16.178484411968384 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=97.

### Post-mortem analysis checklist

- **Time stuck on start screen:** unavailable (visual review did not complete).
- **Time stuck on death or restart screen:** unavailable (visual review did not complete).
- **Time stuck in menus:** unavailable (visual review did not complete).
- **Time repeating actions without visible results:** unavailable (visual review did not complete).
- **Time without input during active gameplay:** unavailable (visual review did not complete).
- **Approximate state time from adjacent screenshots:** unavailable.
- **Trace candidates for visual confirmation:** 39 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 7.464626919994771; p95 16.178484411968384; max 16.178484411968384 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 97.


### Visual summary

ValidationError: ['abc1d5e8b495489ca53bb2e9ecc8480e', '7edeb52b645e4a99801e192c60cda86d', 'f399a9bc401f4df6a68624751553070a', 'bbad07a54aa94bcaa519327b3afa6969', '90819a4dedcf4731bb8118806f53bc6c', '47349900f6a7426b815da1bbf1d41143', '556323800bd5407e935582d04cdfe0a9', '2349f92f7c0d4193b16a2feec165513d', 'b46a8fc279de4f3296ba7b8fbaf26ec0', '60f92915dd7342e180d9e380b0a0bb77', '8fff7672e76945c58403456bff7732b6', '3b369e823fe94b7aa193fcb0e49adf3b', '4be8f688d846450580f4ccf6a61b2e07', '4e6f27f4f141407dba19402de03491ab', 'cb405837f9cd4a3c82cda5204853f71f', '49dd064a37894e76bbe5915728859ce1', 'eeb375ed48c6499da8030c14a81332b6', '3258aa517b8c42f5ab513d5cfe2f0d3a', 'c8365431c5194fde8c864025dc76c119', 'f0ac1fe88ed8448684331c797a3b3899', 'f721651a5b7d47b8a2e77d6f3f0fabe7', '0a4f1daa7c5e494bbc6e567c1ca28d0c', '949dcff092824fb59a36321f86e089a3', '7d50d9571198400abfcfce8e6684e4f8', '1c7301f2551f43adaf84022b4a944b81', '5db5b39a9060429cac4a2db6f1eb9909', 'c8365431c5194fde8c864025dc76c119', '0a8c994c1a4e423d82d710d1770217cc', '9096e08860a54937ba01ac0ead54e138', '0374188a03f744e1a902eae40523a12c', 'e82acc386c06420f8e3d1cad06d8cf49', 'fa92884a4612404fb1cac352e98308ea', '1b6e6377c63046749d7803e744494b19', '2188108ef4674dc1a395ef26fe43dc89', '54b51eefd9d54106898bff59c6406bfa'] has non-unique elements

Failed validating 'uniqueItems' in schema['properties']['problems']['items']['properties']['execution_ids']:
    {'type': 'array', 'items': {'type': 'string'}, 'uniqueItems': True}

On instance['problems'][3]['execution_ids']:
    ['abc1d5e8b495489ca53bb2e9ecc8480e',
     '7edeb52b645e4a99801e192c60cda86d',
     'f399a9bc401f4df6a68624751553070a',
     'bbad07a54aa94bcaa519327b3afa6969',
     '90819a4dedcf4731bb8118806f53bc6c',
     '47349900f6a7426b815da1bbf1d41143',
     '556323800bd5407e935582d04cdfe0a9',
     '2349f92f7c0d4193b16a2feec165513d',
     'b46a8fc279de4f3296ba7b8fbaf26ec0',
     '60f92915dd7342e180d9e380b0a0bb77',
     '8fff7672e76945c58403456bff7732b6',
     '3b369e823fe94b7aa193fcb0e49adf3b',
     '4be8f688d846450580f4ccf6a61b2e07',
     '4e6f27f4f141407dba19402de03491ab',
     'cb405837f9cd4a3c82cda5204853f71f',
     '49dd064a37894e76bbe5915728859ce1',
     'eeb375ed48c6499da8030c14a81332b6',
     '3258aa517b8c42f5ab513d5cfe2f0d3a',
     'c8365431c5194fde8c864025dc76c119',
     'f0ac1fe88ed8448684331c797a3b3899',
     'f721651a5b7d47b8a2e77d6f3f0fabe7',
     '0a4f1daa7c5e494bbc6e567c1ca28d0c',
     '949dcff092824fb59a36321f86e089a3',
     '7d50d9571198400abfcfce8e6684e4f8',
     '1c7301f2551f43adaf84022b4a944b81',
     '5db5b39a9060429cac4a2db6f1eb9909',
     'c8365431c5194fde8c864025dc76c119',
     '0a8c994c1a4e423d82d710d1770217cc',
     '9096e08860a54937ba01ac0ead54e138',
     '0374188a03f744e1a902eae40523a12c',
     'e82acc386c06420f8e3d1cad06d8cf49',
     'fa92884a4612404fb1cac352e98308ea',
     '1b6e6377c63046749d7803e744494b19',
     '2188108ef4674dc1a395ef26fe43dc89',
     '54b51eefd9d54106898bff59c6406bfa']

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 4.412101369001903s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.812015596020501s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.2130730579956435s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.813193510985002s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.212246703973506s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.614248008991126s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.012686965987086s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.610631728020962s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.41306974197505s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.81232527102111s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.012114548007958s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 26.41195220098598s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.810546129010618s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.01117188599892s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.411475774017163s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.810463742003776s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.01123003399698s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.411065292020794s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.811017839005217s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.011766728013754s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.41051477601286s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.811375789984595s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 36.41064625896979s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.81094165198738s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 38.010436978016514s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 38.41105480497936s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.81117804400856s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.01014619000489s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 40.412037207977846s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 40.811315529979765s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.01074828801211s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 42.41067012900021s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 42.811070227005985s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 44.01285839697812s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.41036218800582s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 44.81197764800163s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 48.41013259399915s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.80949125799816s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.01019369001733s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 50.411340239981655s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.809687995992135s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.01028436800698s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.41054422297748s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.810264014988206s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.01033526298124s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 54.41104189597536s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.80959061899921s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 56.011080930009484s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 56.410794119001366s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.80964175402187s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.413351967989s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.81004651996773s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 62.00942680001026s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 62.409069076005835s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.80961495800875s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.00886406097561s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.41100090101827s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.81092238001293s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 66.00929354596883s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 66.40879472799134s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.8086006109952s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 68.00915457296651s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.40913696796633s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 68.8100925500039s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 72.40951132797636s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.8087932979688s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 74.0102659050026s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 74.40880379796727s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.80940227897372s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.00965618802002s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.40983828698518s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.80950788396876s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.00988430401776s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 78.40861439699074s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.80916121101473s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 80.00974639196647s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.4087967069936s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.80883061798522s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 84.40937777300132s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.80892950901762s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.00820600398583s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 86.40792606701143s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.80903343198588s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 88.00849872198887s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 88.40875406801933s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.8091206739773s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 90.00857374002226s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 90.40859644999728s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.80751901498297s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.0082333299797s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.40813594398787s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 92.80777661601314s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.40798105899012s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.80883547099074s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 98.00926596199861s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 98.40838902298128s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.80822264798917s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2022-20261220_070827-gcastarter_r03_01_asteroid_capitalist

Duration: 100.28s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 10.218320570154381/16.264689186995383/16.264689186995383 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~7.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~11.7s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~80.0s, death_or_restart ~11.7s, start_screen ~7.6s.
- **Trace candidates for visual confirmation:** 4 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 10.218320570154381; p95 16.264689186995383; max 16.264689186995383 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 1.0–8.6s (7.6s):** The title screen remained visible through the sampled interval; early attempted controls did not start gameplay until later.
  - Screenshots: [1.0s](../episodes/v2022-20261220_070827-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000020.jpg), [3.8s](../episodes/v2022-20261220_070827-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000076.jpg), [8.6s](../episodes/v2022-20261220_070827-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000172.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 88.6–100.3s (11.7s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [88.6s](../episodes/v2022-20261220_070827-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001772.jpg); actions: none recorded.
  - Cause (unknown): not established.

### Visual summary

Gameplay began after the opening title-screen delay, then earned score from 0 to 460 before reaching the congratulations screen. Long repeated click sequences cannot generally be labeled ineffective because the score and/or player position changed. Deterministic metrics: strategic LLM latency mean 10.218320570154381 s, p95/max 16.264689186995383 s; 7 requests and 7 responses. No script validation or execution failures. Requested-input discrepancies are present, but actual physical input was confirmed for each listed discrepancy; they do not establish a causal gameplay failure.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `asteroid-capitalist-strafe-fire-right`: a+left at (0.84, 0.37) for 500ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 1.2037742680404335s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.6038814770290628s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 2.0011666680220515s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.4014742330182344s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.818298374011647s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.4626617270405404s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.852945405000355s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.2525703080464154s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.637385730049573s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.056018847040832s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_070827-gcastarter_r03_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 7 responses; latency mean/p95/max = 7.773832428002996/12.97911140602082/12.97911140602082 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=94.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~10.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~74.5s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~14.2s, death_or_restart ~74.5s, start_screen ~10.8s.
- **Trace candidates for visual confirmation:** 40 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 7.773832428002996; p95 12.97911140602082; max 12.97911140602082 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 94.

### Detected problems

- **start_screen 0.6–11.4s (10.8s):** Initial title screen with “press space to start.” A Space input was physically confirmed, but the screen remains a start screen at the first sample.
  - Screenshots: [0.6s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000012.jpg), [5.6s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000112.jpg), [11.4s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000228.jpg); actions: idle ×3, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 16.4–21.6s (5.2s):** Gameplay shown at 11.4s is followed by a title/restart screen at 16.4s. Score is 15 at both the gameplay sample and restart screen; the intervening lifecycle transition is visible, but its precise cause is not established.
  - Screenshots: [16.4s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000328.jpg), [21.6s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000432.jpg); actions: idle ×3, ArrowDown+ArrowLeft, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 30.8–100.1s (69.3s):** Gameplay at 26.0s is followed by a title/restart screen at 30.8s. No input is confirmed during much of this transition; the exact transition cause is not established.
  - Screenshots: [30.8s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000616.jpg), [34.6s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000692.jpg), [38.4s](../episodes/v2022-20261220_070827-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000768.jpg); actions: ArrowUp, ArrowDown, ArrowRight, idle ×2.
  - Cause (unknown): not established.

### Visual summary

There are two brief active gameplay periods, with score changes including drops that count as visible action-correlated changes. The run then remains on a title/restart screen for about 69 seconds; this is not an input-free active-gameplay interval. Deterministic trace metrics report strategic latency mean 7.773832428002996s, p95 12.97911140602082s, max 12.97911140602082s; 1 unanswered request, no failures/timeouts/invalid responses. The trace reports many requested-versus-executed missing-key discrepancies, but each listed discrepancy also has actual_input_confirmed=true; the supplied screenshots do not establish their visual effects.

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `line-hold-up-500ms`: ArrowUp for 500ms; selected by the CPU 10 time(s).

### Requested versus executed inputs

- At 4.409978187002707s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.810846474021673s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.212074787996244s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.81259697698988s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.210502978996374s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.611539553035982s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.011244016001s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.610398199001793s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.212395736016333s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 29.009410966013093s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.411507178039756s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 29.810585767030716s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.01017868501367s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.41016618901631s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.809492523025256s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 33.009027263033204s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 33.41001989401411s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.80840233503841s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 35.00917771301465s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.41023358301027s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 35.80879378900863s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 37.01013444800628s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 37.40919010300422s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 37.808965859992895s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.40820289601106s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 41.810002522019204s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 43.00766168104019s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.40838348399848s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 43.808831461996306s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 45.009199016029015s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 45.40891477902187s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 45.808512723015156s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 47.008260472037364s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.40824110299582s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.80798132403288s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 49.00923305703327s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.407759690016974s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 49.808174175035674s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 53.407920218014624s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 53.80915524403099s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 55.0084941360401s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.40885353804333s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 55.808059976028744s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.00868474203162s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.40854140103329s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 57.808039024996106s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.009354147012345s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.40824177704053s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 59.808399820991326s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 61.008285420015454s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.40818244504044s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 61.80715480301296s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 65.40746255998965s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 65.80831691203639s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 67.0073676329921s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.40748447104124s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 67.80673407902941s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 69.00884894200135s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.40726539603202s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 69.80842881801073s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.00819168699672s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.40936517703813s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 71.80746329500107s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 73.00812864699401s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.40703293803381s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 73.80711707402952s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 77.40689923398895s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 77.80743174202507s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 79.00671270600287s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 79.40779671800556s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 79.80729813099606s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 81.00733479199698s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 81.40660190401832s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 81.8062620430137s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 83.00698766799178s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 83.40774211200187s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 83.80739095102763s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 85.00672662700526s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.40750135900453s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 85.80657195200911s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 89.40695872000651s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.80881419003708s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 91.00654518400552s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.40625425399048s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 91.80634423100855s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.0072363790241s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 93.40652611403493s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 93.8071965299896s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.00682244100608s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.4064774819999s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 95.80692364601418s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.00728532799985s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.4073371340055s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 97.80709602800198s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2022-20261220_070827-gcastarter_r04_01_asteroid_capitalist

Duration: 100.29s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 4 responses; latency mean/p95/max = 11.826755184243666/13.562394575972576/13.562394575972576 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.6s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~91.1s, start_screen ~8.6s.
- **Trace candidates for visual confirmation:** 3 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 11.826755184243666; p95 13.562394575972576; max 13.562394575972576 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.6–9.2s (8.6s):** The title screen and Play button remain visible after early inputs; gameplay had not started yet. Adjacent screenshot samples bound this interval approximately.
  - Screenshots: [0.6s](../episodes/v2022-20261220_070827-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg), [3.8s](../episodes/v2022-20261220_070827-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000076.jpg), [9.2s](../episodes/v2022-20261220_070827-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000184.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, w + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 20.6–21.6s (1.0s):** Trace shows no confirmed physical input; active gameplay is visible in the adjacent samples. Score remains 40 across the surrounding score samples. This short gap may be intentional waiting; no contrary evidence establishes a cause.
  - Screenshots: [23.0s](../episodes/v2022-20261220_070827-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000460.jpg), [18.2s](../episodes/v2022-20261220_070827-gcastarter_r04_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000364.jpg); actions: left mouse ×14, s + left mouse, ArrowRight+ArrowUp, w + left mouse ×2, idle, d + left mouse ×2, a + left mouse, ArrowUp+w.
  - Cause (unknown): not established.

### Visual summary

Gameplay started after an approximately 3.2-second title-screen interval. Score then rose substantially to 500 before a likely death/restart reset around 81.8–87.2s; play resumed and reached 120. The repeated clicking spans coincided with score and/or player-position changes, so they are not established as no-result periods. Deterministic strategic latency is 4 responses, mean 11.826755184243666s, p95/max 13.562394575972576s; 1 of 5 requests was unanswered. Trace reports requested/observed input discrepancies, but actual physical input was confirmed for each listed execution; these metrics alone do not establish a gameplay cause.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `strafe-left-fire-right`: a+left at (0.90, 0.35) for 900ms; selected by the CPU 2 time(s).
- `evade-up-left-fire-nearby-rivals`: w+a+left at (0.55, 0.68) for 900ms; selected by the CPU 2 time(s).
- `break-from-left-edge-fire-right`: d+s+left at (0.75, 0.20) for 900ms; selected by the CPU 2 time(s).
- `last-life-dodge-down-right-fire`: s+d+left at (0.80, 0.65) for 900ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 0.8017752070445567s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.2004186990088783s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.6025168250198476s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.0186566920019686s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.436558456043713s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.286466582037974s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.669391045055818s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.069565299025271s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.486060904047918s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.899526400025934s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_070827-gcastarter_r04_02_off_line

Duration: 100.21s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 8.421722823695745/15.03703497495735/15.03703497495735 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=96.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~79.0s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~15.2s, death_or_restart ~79.0s, start_screen ~5.0s.
- **Trace candidates for visual confirmation:** 39 input-free; 10 repeated-action windows.
- **Strategic LLM latency:** mean 8.421722823695745; p95 15.03703497495735; max 15.03703497495735 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 96.

### Detected problems

- **start_screen 1.0–6.0s (5.0s):** Initial title screen; Space was pressed at 0.795s, then gameplay began before the next screenshot. The title screen is only classified as start screen before active gameplay.
  - Screenshots: [1.0s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000020.jpg), [6.0s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000120.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, ArrowLeft, Space.
  - Cause (unknown): not established.
- **death_or_restart 6.0–11.0s (5.0s):** Gameplay ended and the title/restart screen was visible by 11s. The score had fallen from 12 to 2 during the sampled gameplay interval; movement inputs were confirmed, but the precise death cause is not directly established.
  - Screenshots: [6.0s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000120.jpg), [11.0s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000220.jpg); actions: ArrowUp, ArrowDown+ArrowLeft, ArrowRight+ArrowUp, Space, idle.
  - Cause (unknown): not established.
- **death_or_restart 16.6–37.4s (20.8s):** Title/restart screen persisted, with score rising from 10 to 15 before ending at 15. This is an apparent second run followed by death/restart. Repeated no-input actions during the run cannot be labeled ineffective because score changed.
  - Screenshots: [16.6s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000332.jpg), [20.4s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000408.jpg), [24.2s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000484.jpg); actions: idle ×2, ArrowUp, ArrowDown+ArrowRight, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 47.0–100.2s (53.2s):** Gameplay ended by 47s, with title/restart screen showing current score 15 and high score 28. Gameplay scores rose during this interval, so the inputs did produce visible results; no direct evidence establishes what caused death.
  - Screenshots: [47.0s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000000940.jpg), [50.8s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001016.jpg), [54.6s](../episodes/v2022-20261220_070827-gcastarter_r04_02_off_line_off_line/screenshots/frame-000001092.jpg); actions: ArrowUp ×2, ArrowDown ×2, ArrowRight.
  - Cause (unknown): not established.

### Visual summary

The episode has two brief gameplay periods (approximately 2.2–11s and 37.4–47s), both followed by title/restart screens. The initial Space input started the game; a later 52.8s span remained on the restart screen while directional/no-input actions were issued. Score changes during active gameplay mean those repeated actions cannot be called ineffective. Deterministic metrics report seven strategic requests/responses, mean latency 8.421722823695745s, p95/max 15.03703497495735s, no failures, and numerous requested-versus-observed missing-key discrepancies with actual physical input confirmed; these are discrepancies, not proof that game controls failed.

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 4.811271403043065s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 5.211491914000362s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.6119359860313125s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 10.214371756999753s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.611049675033428s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.01071097701788s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.411136123002507s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.610788904014044s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 18.011446707008872s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 18.410590457031503s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.611066173005383s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 20.010802055010572s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 20.4115031590336s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 21.61128395103151s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.011154125037137s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 22.411445239034947s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 23.618843551026657s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.01983670302434s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 24.415526279015467s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.016695433994755s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.413276183011476s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 29.620141713996418s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.01576388301328s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.41279118100647s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.619320882018656s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.01841182302451s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.41374110302422s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 34.018980459019076s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 40.61596610798733s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 45.41281653899932s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 45.8113212690223s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 47.01829495403217s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.4146795340348s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.81127825699514s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 49.01299335999647s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 49.41819597402355s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 49.81724443600979s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.01690507202875s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 51.4180120480014s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 51.818236988037825s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 53.01764108199859s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.418635888025165s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 53.818576844991185s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.41791786701651s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 57.81741197500378s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.016761467035394s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.41742198501015s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 59.818725810036995s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 61.01691020501312s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 61.418578765005805s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 61.81909678602824s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.01827548700385s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 63.417156253999565s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 63.81749652000144s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 65.01698917103931s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.4178243370261s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 65.81802819704171s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 69.0178127050167s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.4170157960034s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 69.818679678021s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.01643218199024s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.41569491499104s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 71.81825407699216s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 73.01720035204198s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 73.41728797502583s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 73.81707452202681s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 75.01902827300364s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 75.41654918598942s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 75.81737860100111s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 77.0151756790001s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.41581186099211s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 77.81428048398811s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 81.41563599801157s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 81.81795031100046s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 83.01701140200021s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 83.41867856902536s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 83.81619447300909s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 85.01663939200807s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 85.4169052290381s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 85.81903746898752s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.01647513202624s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 87.41563490300905s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 87.81577175704297s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 89.01710233802442s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 89.41573838604381s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.81718817498768s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.41631695901742s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 93.81722678500228s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.01582395500736s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.41651519999141s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 95.8174477990251s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 97.01605871401262s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 97.41620678000618s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 97.81571474403609s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 99.01573426404502s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 99.41779552103253s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.

## asteroid_capitalist — v2022-20261220_070827-gcastarter_r05_01_asteroid_capitalist

Duration: 101.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 13.326152585214004/16.11405672499677/16.11405672499677 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~7.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~18.1s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~75.2s, death_or_restart ~18.1s, start_screen ~7.2s.
- **Trace candidates for visual confirmation:** 5 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 13.326152585214004; p95 16.11405672499677; max 16.11405672499677 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.6–7.8s (7.2s):** Title/instructions screen persisted through the first two samples before gameplay began. Inputs were attempted, but the title remained visible; no cause for the delay is directly established.
  - Screenshots: [0.6s](../episodes/v2022-20261220_070827-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg), [3.4s](../episodes/v2022-20261220_070827-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000068.jpg), [7.8s](../episodes/v2022-20261220_070827-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000156.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, idle.
  - Cause (unknown): not established.
- **death_or_restart 83.0–101.1s (18.1s):** By the next sampled screenshot after active gameplay, the game is on the completed-run title screen showing $480. The transition occurred sometime between the active gameplay sample and this title/result sample; no death or restart cause is established.
  - Screenshots: [83.0s](../episodes/v2022-20261220_070827-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001660.jpg), [99.8s](../episodes/v2022-20261220_070827-gcastarter_r05_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001996.jpg); actions: left mouse ×3, d + left mouse ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay began after a roughly 3.4-second title-screen interval and reached $480 before the completed-run screen. Scores improved across most of the episode, so the long repeated-left-action candidates are not uniformly ineffective. Two sampled stretches show no score gain despite repeated left-button actions. There was a 14.2-second input-free interval while the last sampled state was active gameplay; it may have been intentional, and the screenshots do not establish its cause. Deterministic metrics report 5 strategic requests and 5 responses, mean latency 13.326152585214004 s, p95 16.11405672499677 s, max 16.11405672499677 s, and zero failures/timeouts/invalid responses. Script validation and execution failures are zero. Requested-versus-observed discrepancies are present in supplied trace records, but each lists actual_input_confirmed=true; no cause is established from those discrepancies alone.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `capitalist-retreat-fire-right`: a+left at (0.90, 0.35) for 1000ms; selected by the CPU 2 time(s).
- `capitalist-diagonal-evasion-fire`: s+a+left at (0.85, 0.08) for 800ms; selected by the CPU 2 time(s).
- `capitalist-last-life-breakaway`: d+s+left at (0.80, 0.25) for 700ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 0.9156689969822764s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.3621785760042258s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.8145339679904282s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.253489647002425s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.7183161409921013s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.6858395229792222s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.157254135003313s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.5849915239959955s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.053471126011573s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.460945666010957s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_070827-gcastarter_r05_02_off_line

Duration: 100.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 8 requests; 8 responses; latency mean/p95/max = 6.039542207377963/12.398670586000662/12.398670586000662 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=104.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~88.7s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~5.4s, death_or_restart ~88.7s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 39 input-free; 6 repeated-action windows.
- **Strategic LLM latency:** mean 6.039542207377963; p95 12.398670586000662; max 12.398670586000662 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 104.

### Detected problems

- **start_screen 1.2–6.0s (4.8s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [1.2s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000024.jpg), [6.0s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000120.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, ArrowLeft, Space.
  - Cause (unknown): not established.
- **death_or_restart 6.0–11.0s (5.0s):** After active gameplay, score falls from 12 to 0 and the next screenshot is the title/restart screen. This is a lifecycle transition to restart state.
  - Screenshots: [6.0s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000120.jpg), [11.0s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000220.jpg); actions: ArrowUp, ArrowDown+ArrowLeft, ArrowRight+ArrowUp, Space, idle.
  - Cause (confirmed): Score reset and title/restart screen are visible after gameplay; specific cause of death is not established..
- **death_or_restart 16.4–100.1s (83.7s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [16.4s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000328.jpg), [20.2s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000404.jpg), [23.8s](../episodes/v2022-20261220_070827-gcastarter_r05_02_off_line_off_line/screenshots/frame-000000476.jpg); actions: ArrowRight, idle ×4.
  - Cause (unknown): not established.

### Visual summary

One brief gameplay segment reached score 12, then the display returned to active gameplay with score 0 and subsequently to the title/restart screen showing 15. For the remainder of sampled time the screen stayed at that restart screen despite repeated input. Strategic model latency metrics are mean 6.039542207377963 s, p95 12.398670586000662 s, max 12.398670586000662 s (8 requests, 8 responses). Trace reports many requested-versus-observed key discrepancies, but actual input was confirmed; no individual discrepancy is tied by the supplied screenshot samples to a specific visible failure.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 0; registered: 0; rejected: 0.
No registered LLM-generated scripts.

### Requested versus executed inputs

- At 5.010310652956832s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 5.408983899978921s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.8109574929694645s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 10.40775135497097s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.806856520997826s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 16.20799404400168s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.606828333984595s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.807019767002203s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 18.207481661986094s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 18.607023429009132s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 19.806748977978714s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 20.207732771988958s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 20.60634510498494s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 21.806457930011675s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 22.20719541196013s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 22.607299705967307s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 23.8069210780086s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.207361181965098s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 24.60608452395536s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.206839310994837s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.606589890958276s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 29.808323217963334s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.206994612002745s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.607460364000872s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 31.807288615964353s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.20728372398298s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.606855969002936s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 33.80730947299162s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 34.20642705500359s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 34.60766776197124s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 35.80713035695953s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.205983441963326s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 36.60636270098621s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.20592563197715s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 40.606335087970365s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 41.805665495980065s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 42.20646771899192s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 42.605824930011295s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 43.80597535596462s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 44.20788449700922s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.606702626973856s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 45.80632228596369s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 46.2064271409763s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 46.606596747005824s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 47.805959774006624s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.20610931399278s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 48.6058304879698s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.206800710002426s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.60576558398316s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 53.80631523899501s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.20826396497432s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 54.60648641595617s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 55.806446595990565s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.208492723992094s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 56.60564082796918s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 57.8064607809647s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 58.20546355796978s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 58.60483936400851s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 59.80684757698327s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.20590816100594s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 60.60621648799861s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.20495143398875s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.60559109196765s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 65.80520161398454s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.20503930700943s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 66.60599213396199s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 67.80466621898813s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 68.20431235199794s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.60561640799278s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 69.80621009599417s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 70.20526378700742s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 70.60634931299137s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 71.80503528995905s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.20481193996966s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 72.60501364496304s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.20603281899821s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.60500626999419s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 77.80430397600867s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.20591456600232s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 78.60523036995437s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 79.80673078098334s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.20439897000324s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.60635399800958s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 81.8051056980039s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 82.20567321201088s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 82.6068487970042s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 83.80533656099578s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.20460124895908s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 84.60488351696404s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.8055067390087s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.20475323300343s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 88.60522281198064s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 89.80487197695766s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.20489628100768s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 90.60572374198819s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 91.80412701895693s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 92.20417798199924s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.60522632795619s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 93.80419159895973s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 94.20364168396918s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 94.60415134899085s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 95.8030400259886s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.2053186710109s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 96.60381833300926s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
