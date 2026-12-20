# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — v2027-20261220_081516-gcastarter_r01_01_asteroid_capitalist

Duration: 101.90s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 4 responses; latency mean/p95/max = 17.570410917280242/20.02384846401401/20.02384846401401 s; failed=0, timeouts=0, invalid=0, unanswered=1.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=10.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~8.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~13.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~80.1s, death_or_restart ~13.6s, start_screen ~8.0s.
- **Trace candidates for visual confirmation:** 5 input-free; 10 repeated-action windows.
- **Strategic LLM latency:** mean 17.570410917280242; p95 20.02384846401401; max 20.02384846401401 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 1.
- **Script execution errors:** validation 0; execution 0; input discrepancies 10.

### Detected problems

- **start_screen 0.2–8.2s (8.0s):** The title screen with Play remained visible across these samples despite attempted inputs. The shown signatures include left-click and ArrowUp, while feedback reports those key requests missing in executions 1431cde50ab34cd3bb89bf59e1dca485 and 484a8e16cbfe47b0b05412de4bebfb58; confirmed physical input does not establish that Play was activated.
  - Screenshots: [0.2s](../episodes/v2027-20261220_081516-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [3.2s](../episodes/v2027-20261220_081516-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000064.jpg), [8.2s](../episodes/v2027-20261220_081516-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000164.jpg); actions: ArrowUp, ArrowLeft, left mouse ×2, d + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 66.4–80.0s (13.6s):** A title/restart screen appears after active gameplay and the score resets from 460 to 0. The adjacent samples bound the transition; screenshots do not establish why the run ended.
  - Screenshots: [66.4s](../episodes/v2027-20261220_081516-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001328.jpg), [80.0s](../episodes/v2027-20261220_081516-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001600.jpg); actions: d + left mouse ×2, w, left mouse, w + left mouse.
  - Cause (unknown): not established.

### Visual summary

The episode begins on the title screen, enters active gameplay, earns score, and later returns to the title/restart screen before a second run. Repeated firing actions often coincide with score or player-position changes, so they are not labeled as ineffective. One 10-second input-free interval is flagged because neighboring evidence shows gameplay, though intentional waiting remains possible. Deterministic latency: 4 responses, mean 17.570410917280242 s, p95/max 20.02384846401401 s; one request was unanswered. Execution trace reports 0 validation or execution failures and 10 requested/executed discrepancies, all with actual input confirmed.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 5; registered: 5; rejected: 0.
- `engage-upper-right`: d+left at (0.80, 0.30) for 500ms; selected by the CPU 7 time(s).
- `sweep-right-band`: d+left at (0.80, 0.25) for 300ms; d+left at (0.80, 0.50) for 300ms; selected by the CPU 8 time(s).
- `right-edge-recovery-barrage`: d for 250ms; d+left at (0.80, 0.40) for 500ms; selected by the CPU 2 time(s).
- `rise-into-upper-band-barrage`: w for 200ms; w+left at (0.75, 0.15) for 400ms; selected by the CPU 4 time(s).
- `restart-play-then-upper-sweep`: left at (0.50, 0.62) for 50ms; w+left at (0.75, 0.20) for 300ms; d+left at (0.80, 0.35) for 300ms; selected by the CPU 2 time(s).

### Requested versus executed inputs

- At 0.43310414598090574s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 0.8175115170306526s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 1.2163651559967548s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 1.6350194499827921s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.0508048119954765s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 2.8849816430010833s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 3.2840404990129173s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 3.683336218993645s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.084745674976148s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 4.4990593870170414s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — v2027-20261220_081516-gcastarter_r01_02_off_line

Duration: 100.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 5 requests; 5 responses; latency mean/p95/max = 12.934779612987768/24.388961119984742/24.388961119984742 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=103.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~10.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~83.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~5.3s, death_or_restart ~83.8s, start_screen ~10.8s.
- **Trace candidates for visual confirmation:** 40 input-free; 5 repeated-action windows.
- **Strategic LLM latency:** mean 12.934779612987768; p95 24.388961119984742; max 24.388961119984742 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 103.

### Detected problems

- **start_screen 0.2–11.0s (10.8s):** Initial title screen persisted while there was no confirmed physical input from 0.4 to 1.8s; Space was then confirmed and gameplay began by the next sample. Likely ordinary startup/wait, not a fault.
  - Screenshots: [0.2s](../episodes/v2027-20261220_081516-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [5.2s](../episodes/v2027-20261220_081516-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000104.jpg), [11.0s](../episodes/v2027-20261220_081516-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000220.jpg); actions: idle ×3, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 16.0–99.8s (83.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [16.0s](../episodes/v2027-20261220_081516-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000320.jpg), [19.8s](../episodes/v2027-20261220_081516-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000396.jpg), [23.6s](../episodes/v2027-20261220_081516-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000472.jpg); actions: idle ×2, ArrowUp, ArrowDown, Space.
  - Cause (unknown): not established.

### Visual summary

Gameplay was briefly active and reached score 15, then the game returned to its title/restart screen by 16s. Most subsequent inputs coincided with a long unchanged title screen, with gameplay visible again at 99.8s. The late observed score change from 15 to 8 and resumed player display are action-correlated. Deterministic metrics report 5/5 strategic responses, mean latency 12.9348s, p95/max 24.3890s; script validation/execution failures were zero. Many requested key signatures were absent from observed input, although actual physical input was confirmed for those discrepant executions; no specific resulting screenshot effect can be attributed to a particular discrepancy from the supplied samples.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 32bc4f77763d4ca5bf129a0fc5b01bc1 falls outside the problem interval
- repeating_actions_no_visible_result: execution 8da2a0e213304a68938be12b0650f95f falls outside the problem interval

### LLM-generated scripts

Proposed: 6; registered: 6; rejected: 0.
- `line-track-oscillate`: ArrowUp for 250ms; ArrowDown for 250ms; ArrowUp for 250ms; ArrowDown for 250ms; ArrowUp for 250ms; ArrowDown for 250ms; selected by the CPU 10 time(s).
- `line-recover-right-up`: ArrowRight for 200ms; ArrowUp for 200ms; selected by the CPU 2 time(s).
- `start-tap-space-wait`: Space for 120ms; idle for 300ms; selected by the CPU 0 time(s).
- `start-space-retry`: Space for 100ms; idle for 200ms; Space for 100ms; idle for 200ms; Space for 100ms; selected by the CPU 0 time(s).
- `start-space-probe`: Space for 200ms; idle for 150ms; Space for 250ms; idle for 150ms; Space for 350ms; selected by the CPU 2 time(s).
- `start-space-sustained`: Space for 700ms; idle for 150ms; Space for 400ms; selected by the CPU 1 time(s).

### Requested versus executed inputs

- At 4.0163352899835445s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 4.4151068800129s: missing keys ['ArrowLeft'], missing buttons [], wheel mismatch=False.
- At 4.816015157965012s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 9.415033906989265s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
- At 14.81668190099299s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 15.217560362012591s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 15.61742362997029s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 16.81641435198253s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 17.216492476989515s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 17.616518914990593s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 18.817124688997865s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 19.216527032956947s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 19.616867856006138s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 20.81697405700106s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 21.21721464395523s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 21.616114412958268s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 22.815725349006243s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 23.215998729981948s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 23.616261400980875s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 27.21551141695818s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 27.615722696995363s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 28.81614848296158s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 29.217438247986138s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 29.616894286999013s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 30.81767596199643s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 31.217322341981344s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 31.616609404969495s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 32.81483243696857s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 33.215395286970306s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 33.615683549956884s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 34.81396507995669s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 35.21352781896712s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 35.61446322500706s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 39.21405056095682s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 39.613773447985295s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 40.81679609901039s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 41.21790261595743s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 41.6205404989887s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 42.81612337799743s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 43.21558274398558s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 43.61552524997387s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 44.81652628898155s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 45.2157639299985s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 45.61530504201073s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 46.81498399900738s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 47.21542776597198s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 47.616468999010976s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 51.216258667001966s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 51.61443913500989s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 52.81373467697995s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 53.213890268991236s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 53.61330765095772s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 54.81419951998396s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 55.21305737097282s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 55.614563231007196s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 56.813078742008656s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 57.21213466901099s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 57.61308512598043s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 58.81312815495767s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 59.21366161899641s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 59.61354858498089s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 63.214910086011514s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 63.61484442796791s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 64.81483860401204s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 65.21421583998017s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 65.61596068699146s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 66.81573925598059s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 67.21590439998545s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 67.61493885196978s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 68.81600740295835s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 69.21409794996725s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 69.6142987839994s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 70.81444086896954s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 71.21172721398761s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 71.61321556696203s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 75.21251494099852s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 75.61310959700495s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 76.81316406698897s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 77.21371896099299s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 77.61225511197699s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 78.81307321996428s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 79.21183736401144s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 79.61368926696014s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 80.81608617096208s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 81.21450078999624s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 81.61499971599551s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 82.81483413197566s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 83.21402139100246s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 83.6144855649909s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 87.21532669098815s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 87.61388395901304s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 88.81268997996813s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 89.21227420697687s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 89.61172762798378s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 90.81379616598133s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 91.21438210399356s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 91.61356181296287s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 92.81352215999505s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 93.21442445699358s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 93.61354504799237s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
- At 94.81335305899847s: missing keys ['ArrowUp'], missing buttons [], wheel mismatch=False.
- At 95.21391518897144s: missing keys ['ArrowDown'], missing buttons [], wheel mismatch=False.
- At 95.61552821996156s: missing keys ['ArrowRight'], missing buttons [], wheel mismatch=False.
