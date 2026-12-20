# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist

Duration: 100.31s; visual review: `complete`.

### Trace metrics

Strategic LLM: 4 requests; 4 responses; latency mean/p95/max = 17.64606961798563/20.129547367978375/20.129547367978375 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.4s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.0s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~86.7s, death_or_restart ~4.4s, start_screen ~8.6s.
- **Trace candidates for visual confirmation:** 2 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 17.64606961798563; p95 20.129547367978375; max 20.129547367978375 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.6–9.2s (8.6s):** The game remained on the title/instructions screen despite attempted left-button and ArrowUp actions. Play was visible, but supplied actions do not establish a click on it; confirmed physical feedback also omitted requested ArrowUp/ArrowLeft in several executions and omitted left-button holds in others.
  - Screenshots: [0.6s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg), [4.0s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000080.jpg), [9.2s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000184.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, w + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 74.0–78.4s (4.4s):** The game showed a congratulations/title screen after active play, then returned to gameplay with score reset to 0. This is a post-game lifecycle transition, not an initial start screen.
  - Screenshots: [74.0s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001480.jpg), [78.4s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001568.jpg); actions: left mouse ×3, w + left mouse, ArrowLeft+a.
  - Cause (unknown): not established.
- **no_input_active_gameplay 20.6–21.6s (1.0s):** An input-free interval occurred during active gameplay. Score was still 40 at the surrounding samples; this could be intentional waiting rather than an execution fault.
  - Screenshots: [23.4s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000468.jpg), [18.4s](../episodes/v2022-20261220_073555-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000368.jpg); actions: left mouse ×13, s + left mouse, ArrowRight+ArrowUp, w + left mouse ×2, idle, d + left mouse ×2, ArrowDown+ArrowRight, ArrowLeft, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.

### Visual summary

The initial title screen persisted from 0.6–4.0 s; active play then yielded score through 380 by 74 s, with several lives lost. The post-game congratulations screen appeared at 74.0 s and a second active round was visible by 78.4 s, eventually scoring 220. Repeated left-button actions were not marked ineffective because score or lifecycle changes occurred in the sampled periods. Deterministic metrics report 4/4 strategic responses, mean latency 17.646 s, p95/max 20.130 s, and zero validation or execution failures; requested-versus-confirmed physical input discrepancies are noted for the title-screen interval.

### LLM-generated scripts

Proposed: 4; registered: 4; rejected: 0.
- `evasive-fire-rightward`: a+s+left at (0.82, 0.30) for 900ms; selected by the CPU 2 time(s).
- `sustain-northeast-fire`: a+w+left at (0.50, 0.55) for 1000ms; selected by the CPU 2 time(s).
- `escape-edge-fire-at-pursuers`: s+d+left at (0.20, 0.10) for 850ms; selected by the CPU 2 time(s).
- `sweep-right-while-descending`: s+left at (0.82, 0.34) for 800ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 0.8201550120138563s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 1.203602225985378s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.601145310967695s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.019145910977386s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.435310443979688s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 3.3059892230085097s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.7052121720043942s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.102383048972115s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.518926262971945s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.934559428016655s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2022-20261220_073555-gcastarter_r01_02_off_line

Duration: 100.22s; visual review: `complete`.

### Trace metrics

Strategic LLM: 7 requests; 7 responses; latency mean/p95/max = 9.227601691440213/18.61944779503392/18.61944779503392 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=97.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~84.2s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~10.6s, death_or_restart ~84.2s, start_screen ~4.8s.
- **Trace candidates for visual confirmation:** 41 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 9.227601691440213; p95 18.61944779503392; max 18.61944779503392 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 97.

### Detected problems

- **start_screen 0.6–5.4s (4.8s):** Initial title screen is visible before gameplay starts. Space input at 0.395 s is confirmed; gameplay appears by the next screenshot.
  - Screenshots: [0.6s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000012.jpg), [5.4s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000108.jpg); actions: idle, ArrowRight+ArrowUp, ArrowDown+ArrowLeft, ArrowLeft, Space.
  - Cause (confirmed): The initial title screen required Space to start; Space was physically confirmed..
- **death_or_restart 5.4–10.6s (5.2s):** Gameplay ended and the title/restart screen returned with score 12. It remained through the next sample; subsequent gameplay was active again at 10.6 s.
  - Screenshots: [5.4s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000108.jpg), [10.6s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000212.jpg); actions: ArrowUp, ArrowDown+ArrowLeft, ArrowRight+ArrowUp, Space, idle.
  - Cause (unknown): not established.
- **death_or_restart 16.0–20.6s (4.6s):** Title/restart screen with score 15 followed the active gameplay sample. Gameplay resumed by 20.6 s.
  - Screenshots: [16.0s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000320.jpg), [20.6s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000412.jpg); actions: ArrowRight, idle ×2, ArrowUp, ArrowDown+ArrowRight.
  - Cause (unknown): not established.
- **death_or_restart 25.8–100.2s (74.4s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [25.8s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000516.jpg), [29.4s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000588.jpg), [33.0s](../episodes/v2022-20261220_073555-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000660.jpg); actions: ArrowDown, ArrowUp, ArrowRight, idle ×2.
  - Cause (unknown): not established.

### Visual summary

Gameplay was repeatedly interrupted by returns to the title/restart screen; the final restart screen persisted for roughly 74 seconds. Early score changes show genuine progress during active play, so repeated later inputs are not labeled as ineffective gameplay: they occurred while the restart screen was visible. Deterministic metrics report 7/7 strategic responses, mean latency 9.2276 s, p95/max 18.6194 s, with no failures. Script validation/execution failures were zero. Numerous requested-key discrepancies are recorded, but actual physical input was confirmed for each listed discrepancy; this does not establish a cause for the observed screen state.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 6ff840e7a4744fb6b4b53101d9bdaabb falls outside the problem interval

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `stay-on-line-up-1000ms`: ArrowUp for 1000ms; selected by the CPU 8 time(s).

### Requested versus executed inputs

- At 4.411057023971807s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.813151173002552s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 5.212452720967121s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.811357765982393s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 15.212068105989601s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.611680047004484s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 16.011491339013446s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 17.610189536993857s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 24.411918816971593s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 24.812328585016076s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 26.012412626005244s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 26.409706434002146s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 26.81000374996802s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.010426376014948s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 28.41060020000441s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 28.810152106976602s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.00997572997585s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 30.41072591597913s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 30.81077776098391s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.0101788410102s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 32.41103992500575s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 32.810771528980695s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 36.410658599983435s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 36.81034136097878s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 38.010027265001554s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 38.40978772297967s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 38.81054548296379s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.00972163898405s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 40.41176425101003s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 40.80972288799239s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.00898447498912s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 42.41069872997468s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 42.810904344019946s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 44.01028165896423s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 44.41106257296633s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 44.810796791978646s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 48.40892046998488s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 48.809144316997845s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 50.00983695196919s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 50.41086153301876s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 50.80921631300589s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.010524131008424s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 52.41008746897569s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 52.80916079797316s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.009017542994116s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 54.408636616019066s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 54.80924827198032s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 56.00999910500832s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 56.40893276099814s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 56.80944608198479s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 60.41066131496336s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 60.80884436197812s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 62.00866857601795s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 62.409477873006836s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 62.809255392989144s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.00993279897375s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 64.41047255997546s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 64.80902048299322s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 66.0090583669953s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 66.41055711801164s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 66.8081872370094s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 68.00814294797601s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 68.40867635700852s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 68.80911503796233s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 72.40875861101085s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 72.80790279299254s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 74.00816819397733s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 74.4087270309683s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 74.80941180401715s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.00823293399299s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 76.40792933298508s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 76.80837468698155s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.00842412299244s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 78.40844787599053s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 78.80893119098619s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 80.00817241996992s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 80.40756869496545s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 80.80809921800392s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 84.40818745497381s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 84.80799068300985s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 86.00877441896591s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 86.40801679401193s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 86.80843631998869s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 88.00751643598778s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 88.40858861600282s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 88.80776794400299s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 90.00826216500718s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 90.40882332599722s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 90.80777779099299s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.00733276898973s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 92.40831800701562s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 92.80753262998769s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 96.40864794398658s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 96.80941028299276s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 98.00717094301945s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 98.40873559797183s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 98.80755726300413s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
