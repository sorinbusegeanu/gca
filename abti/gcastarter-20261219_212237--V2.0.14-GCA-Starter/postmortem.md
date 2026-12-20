# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_212237_r01_01_asteroid_capitalist

Duration: 600.40s; visual review: `complete`.

### Trace metrics

Strategic LLM: 19 requests; 19 responses; latency mean/p95/max = 8.92195130821538/20.430393456015736/20.430393456015736 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=2.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~11.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~359.0s across 2 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~228.0s, death_or_restart ~359.0s, start_screen ~11.2s.
- **Trace candidates for visual confirmation:** 24 input-free; 15 repeated-action windows.
- **Strategic LLM latency:** mean 8.92195130821538; p95 20.430393456015736; max 20.430393456015736 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 2.

### Detected problems

- **start_screen 2.2–13.4s (11.2s):** Initial title/instructions screen before active play; a click-like left input is logged, but no screenshot after this point is provided until gameplay is underway.
  - Screenshots: [2.2s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000044.jpg), [13.4s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000268.jpg); actions: idle ×3, left mouse, ArrowLeft+a.
  - Cause (unknown): not established.
- **death_or_restart 100.2–373.0s (272.8s):** The second run's result screen is visible at 373.0 s with earned score 540; the prior sample remains results screen as well.
  - Screenshots: [100.2s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000002004.jpg), [211.0s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000004220.jpg), [297.6s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000005952.jpg); actions: s + left mouse, d + left mouse, w + left mouse, ArrowUp+d, ArrowDown+a.
  - Cause (unknown): not established.
- **death_or_restart 491.6–577.8s (86.2s):** Results screen is visible by 491.6 s after active gameplay; it shows earned score 540. No evidence of active gameplay during this span.
  - Screenshots: [491.6s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000009832.jpg), [513.6s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000010272.jpg), [534.2s](../episodes/gcastarter-20261219_212237_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000010684.jpg); actions: w + left mouse, left mouse ×3, ArrowDown+s.
  - Cause (unknown): not established.

### Visual summary

Three starts of active gameplay are evidenced, with score gains in each. Two runs end on results/title screens displaying $530 and $540, followed by waiting rather than active play; a third run is active at the episode end. Repeated left-click/keyboard action candidates largely coincide with score increases, so they are not labeled ineffective. No direct cause for the results-screen transitions is established. Deterministic latency: 19/19 responses, mean 8.92195130821538 s, p95/max 20.430393456015736 s; no failures or invalid responses. Two requested left-button discrepancies are reported with physical input confirmed: d2c3a9c43656445c9818ebca32efb4c4 and 984638ff20284810a510131ac46d61ce, each missing requested left button. No screenshot/action evidence establishes ineffective repeated gameplay.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution fe7dc60bc8874847a0c5861424c2bfe2 falls outside the problem interval
- death_or_restart: execution 33ee3ca603fe45a790b449748b28f02f falls outside the problem interval
- death_or_restart: execution 42f09912dfa94c23b766926c0632012b falls outside the problem interval

### LLM-generated scripts

Proposed: 13; registered: 13; rejected: 0.
- `exp-fire-forward-left-dodge`: a+left at (0.50, 0.50) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-forward-right-dodge`: d+left at (0.50, 0.50) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-upward`: left at (0.50, 0.25) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-left-lateral`: left at (0.25, 0.50) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-right-lateral`: left at (0.75, 0.50) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-upward-lateral`: left at (0.50, 0.25) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-diagonal-left-up`: a+w+left at (0.50, 0.50) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-diagonal-right-up`: d+w+left at (0.50, 0.50) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-upper-right`: left at (0.75, 0.25) for 200ms; selected by the CPU 2 time(s).
- `exp-fire-dodge-left-long`: a+left at (0.80, 0.50) for 1200ms; selected by the CPU 2 time(s).
- `exp-fire-dodge-right-long`: d+left at (0.80, 0.50) for 1200ms; selected by the CPU 2 time(s).
- `exp-fire-strafe-up-right`: w+d+left at (0.80, 0.50) for 600ms; selected by the CPU 4 time(s).
- `exp-fire-strafe-down-right`: s+d+left at (0.80, 0.50) for 600ms; selected by the CPU 4 time(s).

### Requested versus executed inputs

- At 4.010936543985736s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 6.225770149030723s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## blarglike — gcastarter-20261219_212237_r01_02_blarglike

Duration: 777.84s; visual review: `complete`.

### Trace metrics

Strategic LLM: 17 requests; 17 responses; latency mean/p95/max = 21.24264421411242/60.50539904902689/60.50539904902689 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~777.4s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** start_screen ~777.4s.
- **Trace candidates for visual confirmation:** 1 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 21.24264421411242; p95 60.50539904902689; max 60.50539904902689 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.4–777.8s (777.4s):** The evaluation remained on the initial title screen for the full episode: every supplied screenshot shows “Press Any Key to Begin!” and the trace reports zero confirmed physical input. The repeated empty-input calls did not start gameplay. Requested action signature was empty keys/buttons and physical-input feedback confirmed none; deterministic execution metrics report no script failures or discrepancies. The lack of input may reflect intentional waiting, but there is no visible evidence of gameplay or a transition.
  - Screenshots: [0.4s](../episodes/gcastarter-20261219_212237_r01_02_blarglike_blarglike/screenshots/frame-000000008.jpg), [26.4s](../episodes/gcastarter-20261219_212237_r01_02_blarglike_blarglike/screenshots/frame-000000528.jpg), [52.6s](../episodes/gcastarter-20261219_212237_r01_02_blarglike_blarglike/screenshots/frame-000001052.jpg); actions: idle ×5.
  - Cause (likely): not established.

### Visual summary

No active gameplay, menu, or death/restart screen is observed. The title screen persists throughout the supplied samples. The trace shows 17/17 strategic requests answered with mean latency 21.24264421411242 s, p95 60.50539904902689 s, max 60.50539904902689 s; no script validation/execution failures or requested/executed discrepancies. All 1499 repeated calls requested empty input, and confirmed physical-input observations were zero; thus they are not gameplay actions and cannot establish a gameplay-result failure.

### LLM-generated scripts

Proposed: 1; registered: 1; rejected: 0.
- `start-game-single-left-experiment`: ArrowLeft for 250ms; selected by the CPU 0 time(s).

## cavebots — gcastarter-20261219_212237_r01_03_cavebots

Duration: 600.83s; visual review: `complete`.

### Trace metrics

Strategic LLM: 18 requests; 18 responses; latency mean/p95/max = 11.221659337277137/38.8360664480133/38.8360664480133 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=1; execution failures=0; confirmed requested/executed discrepancies=219.

### Post-mortem analysis checklist

- **Time stuck on start screen:** no interval identified.
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~599.2s.
- **Trace candidates for visual confirmation:** 167 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 11.221659337277137; p95 38.8360664480133; max 38.8360664480133 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 1; execution 0; input discrepancies 219.

### Detected problems

No concrete gameplay problem was identified from the sampled screenshots.

### Visual summary

All supplied screenshots show active gameplay rather than title, menu, death, or restart screens. Energy increases are visible but do not establish objective progress; the player largely remains at the cave entrance. Long input-free spans and repeated ineffective digging are present. Deterministic metrics report strategic latency mean 11.2217 s, p95/max 38.8361 s, 1 rejected script, and no execution failures; no latency-based cause for the visual stalls is established.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: execution a13752f8313f41f4bc6539c337ec8f2b falls outside the problem interval
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### LLM-generated scripts

Proposed: 17; registered: 16; rejected: 1.
- `cavebots-dig-near-tunnel-exit`: left at (0.45, 0.60) for 150ms; selected by the CPU 1 time(s).
- `cavebots-dig-north-tunnel-wall`: left at (0.45, 0.47) for 150ms; selected by the CPU 1 time(s).
- `cavebots-dig-south-tunnel-wall`: left at (0.45, 0.59) for 150ms; selected by the CPU 1 time(s).
- `cavebots-dismiss-defeat`: left at (0.50, 0.66) for 100ms; selected by the CPU 2 time(s).
- `cavebots-restart-after-defeat`: left at (0.50, 0.66) for 100ms; left at (0.50, 0.50) for 100ms; selected by the CPU 1 time(s).
- `cavebots-click-play`: left at (0.50, 0.37) for 100ms; selected by the CPU 3 time(s).
- `cavebots-credits-ok`: left at (0.50, 0.69) for 100ms; selected by the CPU 4 time(s).
- `cavebots-play-from-title`: left at (0.50, 0.37) for 100ms; selected by the CPU 1 time(s).
- `cavebots-play-button-center`: left at (0.50, 0.37) for 100ms; selected by the CPU 1 time(s).
- `cavebots-dismiss-credits-and-return-title`: left at (0.50, 0.69) for 100ms; selected by the CPU 1 time(s).
- `cavebots-play-at-visible-button`: left at (0.50, 0.37) for 100ms; selected by the CPU 1 time(s).
- `cavebots-dig-openable-inner-tunnel-block`: left at (0.50, 0.49) for 150ms; selected by the CPU 0 time(s).
- `cavebots-dig-inner-wall-adjacent-open-ground`: left at (0.47, 0.58) for 150ms; selected by the CPU 0 time(s).
- `cavebots-settings-ok`: left at (0.50, 0.85) for 100ms; selected by the CPU 1 time(s).
- `cavebots-dig-next-interior-block`: left at (0.50, 0.56) for 150ms; selected by the CPU 0 time(s).
- `cavebots-move-core-to-cave`: right at (0.50, 0.56) for 150ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 3.447076057025697s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 5.898469567007851s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 7.91207891900558s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 9.910993710975163s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 11.90982876997441s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 13.905522887012921s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 15.911740336974617s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 17.90789082198171s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 19.90954691299703s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 21.912491636991035s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 23.908980323991273s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 25.90939124999568s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 27.90899654198438s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 29.929280393989757s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 31.918666229990777s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 33.921888359996956s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 35.93581404100405s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 37.93606815900421s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 39.93180808098987s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 41.936056828999426s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 43.93621438398259s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 45.936145770014264s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 47.93529327301076s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 49.9381380630075s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 51.94149462797213s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 53.94590374198742s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 55.941762171976734s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 57.94523146597203s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 59.94301125901984s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 61.93531627499033s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 63.93351475498639s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 65.9361725699855s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 67.9289083200274s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 69.93464453698834s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 71.93754933099262s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 73.94252630602568s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 75.94288945698645s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 77.9404178399709s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 79.93554893299006s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 81.93515590298921s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 83.93483352102339s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 85.9383604900213s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 87.9406780480058s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 89.9418669550214s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 91.93400765501428s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 93.93522354302695s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 248.57905287400354s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 250.5996103939833s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 252.60132946900558s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 254.5941704119905s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 256.6006001359783s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 256.9956381149823s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 258.6174917279859s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 259.0187055870192s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 260.618037497974s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 261.0176745309727s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 262.61716276902007s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 263.0205207989784s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 264.618528743973s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 265.01777934498386s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 266.6147124770214s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 267.01759196200874s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 268.611504814995s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 269.0116073139943s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 270.6096620460157s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 271.01097668899456s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 272.6088813919923s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 273.0118272029795s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 274.612140215002s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 275.0085818429943s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 276.60416376701323s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 277.0103448959999s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 278.6115436949767s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 279.0064891279908s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 280.60393765801564s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 281.00889434298733s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 282.61132575798547s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 283.0082747400156s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 284.6101331739919s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 285.00394116697134s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 286.6087516390253s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 287.0097620569868s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 288.6077751480043s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 289.0116268430138s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 290.60392203798983s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 291.0123080430203s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 292.60990306996973s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 293.00813394697616s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 294.60210337501485s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 295.0084273070097s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 296.60414370300714s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 297.0103753869771s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 298.60332244000165s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 299.0077525799861s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 300.6083939190139s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 300.99953311297577s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 302.608198211994s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 303.01122268202016s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 304.61214123800164s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 305.0127148120082s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 306.6039334399975s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 307.00888068502536s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 308.60981655097567s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 309.00848075497197s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 310.61550556402653s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 311.0116481410223s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 312.61611018999247s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 313.012895338994s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 314.61560489900876s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 315.0118950289907s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 316.6126196149853s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 317.00897669501137s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 318.61402376001934s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 319.00940425298177s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 320.616150034999s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 321.01541188999545s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 322.61653220799053s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 323.00977427099133s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 324.61036531900754s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 325.0164766369853s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 326.6159365029889s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 327.0154342710157s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 328.6106902229949s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 329.01582187297754s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 330.60840557701886s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 331.0044738469878s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 332.60911098797806s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 333.0071701260167s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 334.60560635797447s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 335.00657042698003s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 336.60366429097485s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 337.0078789279796s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 338.6023395360098s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 339.0088271970162s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 340.6156827000086s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 341.0122300129733s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 473.2240991460276s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 474.83539192797616s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 475.23987591301557s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 476.84417759400094s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 477.2419793619774s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 478.8458028109744s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 479.2414436839754s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 480.82932612800505s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 481.2302800429752s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 482.83656326000346s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 483.2352734049782s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 484.83868398098275s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 485.2333807509858s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 486.8355408029747s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 487.23936713300645s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 488.8422344379942s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 489.23882279201644s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 490.8376151570119s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 491.2384741670103s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 492.8372805599938s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 493.2336558959796s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 494.8385987000074s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 495.2372082200018s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 496.84169553400716s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 497.23842562397476s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 498.84103423997294s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 499.2405137249734s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 500.83901654399233s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 501.2344808289781s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 502.8397354889894s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 503.2401053259964s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 504.8342079480062s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 505.2427507399698s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 506.8367490770179s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 507.2324091169867s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 508.83967811998446s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 509.2414122559712s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 510.83602911699563s: missing keys ['r'], missing buttons [], wheel mismatch=False.
- At 511.22973692097s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 513.2332619369845s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 515.2447663579951s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 517.2494796320098s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 519.2559733520029s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 521.2533452620264s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 523.2567483459716s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 525.2547706480254s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 527.2499973649974s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 529.2497143779765s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 531.2501213679789s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 533.2573661200004s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 535.2538224449963s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 537.257877963013s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 539.2584180419799s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 541.244930521003s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 543.2444572389941s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 545.2462082100101s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 547.2410387679702s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 549.2491770240013s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 551.2522187349969s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 553.2582388260053s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 555.2733016979764s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 557.2735931479838s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 559.2718077729805s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 561.2722294870182s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 563.2698515439988s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 565.2652400539955s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 567.2668929920183s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 569.2691063020029s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 571.2634643379715s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 573.2693517900188s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 575.263117398019s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 577.2595848370111s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 579.2630920539959s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 581.2677697319887s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 583.2657758870046s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 585.2687935390277s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 587.2723659910262s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 589.2645777459838s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 591.2744371920126s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 593.2678206919809s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 595.2709083880181s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 597.2695713680005s: missing keys [], missing buttons ['left'], wheel mismatch=False.
- At 599.269071623974s: missing keys [], missing buttons ['left'], wheel mismatch=False.

## off_line — gcastarter-20261219_212237_r01_04_off_line

Duration: 600.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 19 requests; 19 responses; latency mean/p95/max = 6.135272537370359/13.231014257005882/13.231014257005882 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=1.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~28.6s across 1 interval(s).
- **Time stuck on death or restart screen:** ~570.9s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** death_or_restart ~570.9s, start_screen ~28.6s.
- **Trace candidates for visual confirmation:** 4 input-free; 1 repeated-action windows.
- **Strategic LLM latency:** mean 6.135272537370359; p95 13.231014257005882; max 13.231014257005882 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 1.

### Detected problems

- **start_screen 0.6–29.2s (28.6s):** The episode begins on the OFF LINE title/start screen. Space was pressed and confirmed; the next sampled image is already a restart/title screen, so active gameplay was brief or unsampled.
  - Screenshots: [0.6s](../episodes/gcastarter-20261219_212237_r01_04_off_line_off_line/screenshots/frame-000000012.jpg), [29.2s](../episodes/gcastarter-20261219_212237_r01_04_off_line_off_line/screenshots/frame-000000584.jpg); actions: idle ×3, ArrowRight+ArrowUp, ArrowDown+ArrowLeft.
  - Cause (unknown): not established.
- **death_or_restart 29.2–600.1s (570.9s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [29.2s](../episodes/gcastarter-20261219_212237_r01_04_off_line_off_line/screenshots/frame-000000584.jpg), [55.0s](../episodes/gcastarter-20261219_212237_r01_04_off_line_off_line/screenshots/frame-000001100.jpg), [81.0s](../episodes/gcastarter-20261219_212237_r01_04_off_line_off_line/screenshots/frame-000001620.jpg); actions: idle ×5.
  - Cause (unknown): not established.

### Visual summary

The initial title screen received a confirmed Space press. Score briefly rose to 12, then dropped as the run ended; sampled images from 29.2s onward show only the restart/title screen at score 8. The remaining long interval consists of repeated empty-input chunks, not active gameplay. Deterministic metrics report 19 strategic requests and responses, mean latency 6.135272537370359s, p95/max 13.231014257005882s, with no model failures. One execution discrepancy at 16.41474834602559s omitted requested Space despite confirmed physical input; no execution failures or validation failures.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- death_or_restart: execution 1c1ad8e339b940aa8e7d66a339ea9a00 falls outside the problem interval
- repeating_actions_no_visible_result: execution 220a6e355a774fcda3a20691cfa35ca6 falls outside the problem interval

### LLM-generated scripts

Proposed: 3; registered: 3; rejected: 0.
- `experiment-start-and-hold-still`: Space for 100ms; idle for 1000ms; selected by the CPU 0 time(s).
- `experiment-long-space-restart`: Space for 500ms; selected by the CPU 0 time(s).
- `experiment-release-then-space`: idle for 500ms; Space for 500ms; selected by the CPU 0 time(s).

### Requested versus executed inputs

- At 16.41474834602559s: missing keys ['Space'], missing buttons [], wheel mismatch=False.
