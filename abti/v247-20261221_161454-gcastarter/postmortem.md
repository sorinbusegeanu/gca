# Gameplay post-mortem analysis

## asteroid_capitalist — v247-20261221_161454-gcastarter_r01_01_asteroid_capitalist

Duration: 102.43s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~1.0s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~73.4s across 1 interval(s).
- **Approximate state time:** active_gameplay ~101.2s, start_screen ~1.0s.

### Detected problems

- **start_screen 0.2–1.2s (1.0s):** Title screen at the first sample, followed by active gameplay at the next sample. Repeated click execution records are at the Play coordinates; only a transition is apparent, not evidence that every click was ineffective.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [1.2s](../episodes/v247-20261221_161454-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000024.jpg); actions: left mouse, s + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 1.4–74.8s (73.4s):** Long input-free interval while gameplay is visibly active in the sampled frames. This may have been intentional waiting, but the trace shows no input; score stayed $0 through the supplied score samples.
  - Screenshots: [1.2s](../episodes/v247-20261221_161454-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000024.jpg), [0.2s](../episodes/v247-20261221_161454-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [76.4s](../episodes/v247-20261221_161454-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001528.jpg); actions: left mouse ×9, s + left mouse.
  - Cause (unknown): not established.

### Visual summary

The game began from its title screen and entered active play. A long, trace-confirmed no-input interval followed, with score at zero and lives dwindling. Gameplay then appears to restart before a sequence of repeated left-clicks; score finally increased to $20 at 82.8s, then $40 and $60 near the end. No menu or final death screen is visible. Deterministic metrics: 9/9 strategic requests returned; mean latency 6.377572323234442s, p95/max 7.8566652929876s; one validation rejection (aim-up-right-hold), zero execution failures; 40 completed steps, no requested/executed discrepancies. The initial physical input records agree with requested clicks at normalized (0.5,0.625), physically confirmed at (800,625); repetitive later signatures were confirmed left-button input. One mismatch: the first gameplay screenshot is at 1.2s though the deterministic no-input interval begins at 1.4s.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution cff72acbde104e848c98e81647416c8d cited
- repeating_actions_no_visible_result: unknown execution cff72acbde104c708c98e81647416c8d cited

### Strategic LLM Memory

- **Average findings length:** 73.9 words across 9 response(s).
- **Useful discoveries:** The title screen explicitly states WASD/arrows move and mouse aims/shoots. Reviewed gameplay screenshots show enemy formations and asteroids; score is $0 through 81.6s, then rises to $20, $40, and $60. The first finding that the initial shot aimed away from enemies is consistent with its reported cursor location, but the supplied screenshot set does not include most request IDs cited in findings, so those descriptions cannot be independently verified here. Later repeated left-clicks were real physical inputs but did not produce visible score changes on many adjacent samples; some later actions did correlate with increases.
- **Redundant or stale information:** Repeated claims of score $0, enemy formations, and recommendations to aim right/up-right recur across responses without new executed strategic scripts. Several responses reuse earlier aim recommendations even as gameplay state changes. Nine findings were returned, with average 73.88888888888889 words each.
- **Incorrect observations:** The 80s response claims a successful game restart, seven lives, and bullets firing downward, while reviewed screenshot 1528 at 76.4s is active play with eight lives and no title screen; this supports a lifecycle reset inference but not the claimed visible restart or exact seven-life count. The 90s response says only start-click-play executed and bullets point left, but reviewed samples show repeated left-click executions and bullets in screenshots such as 1812/1860. Claims based on unreviewed request screenshots are not treated as verified. Response IDs: 09e5922995554c9c9c02440c30d0762 and e9ebd1c5802e45e488d1f10a9dd761fc.
- **Useful knowledge retained across calls:** Some tactical memory persisted: enemy arcs and the need to aim toward them are carried forward. However, later advice did not reliably use execution history, and the final finding incorrectly claimed no aim scripts were triggered despite the supplied click-action records. The specific instruction to align the cursor with enemy locations was not evidenced as executed by the supplied confirmed repeated-click signatures.
- **Recommended improvements:** Separate verified screenshot facts from inherited claims, and label request screenshots absent from reviewed_screenshot_ids as unverified. At each response, reconcile score/lives and exact executed inputs against the trace before carrying memory forward. Treat cursor aiming as an action only when mouse position is present in the execution record; repeated clicks without position changes should not be described as aimed fire. Keep lifecycle states distinct from active gameplay, and avoid causal claims that are not directly established.

## off_line — v247-20261221_161454-gcastarter_r01_02_off_line

Duration: 100.11s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.4s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.0s across 2 interval(s).
- **Approximate state time:** active_gameplay ~91.1s, death_or_restart ~4.4s, start_screen ~4.4s.

### Detected problems

- **start_screen 0.2–4.6s (4.4s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000004.jpg), [4.6s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000092.jpg); actions: ArrowDown+Space, Space ×4.
  - Cause (unknown): not established.
- **death_or_restart 8.6–13.0s (4.4s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [8.6s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000172.jpg), [13.0s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000000260.jpg); actions: Space ×5.
  - Cause (unknown): not established.
- **no_input_active_gameplay 57.4–58.4s (1.0s):** A trace gap requires visual review, but adjacent reviewed samples show changing scores and active gameplay; this brief no-input interval may be intentional observation/waiting. No screenshot directly samples the interval, so inactivity in active gameplay is not confirmed.
  - Screenshots: [55.8s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001116.jpg), [60.6s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001212.jpg); actions: Space ×18.
  - Cause (unknown): not established.
- **no_input_active_gameplay 90.4–91.4s (1.0s):** A trace gap occurs amid active gameplay samples and may be intentional waiting. The adjacent screenshots do not show a pause/menu or establish a gameplay failure during the gap.
  - Screenshots: [91.2s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001824.jpg), [86.6s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001732.jpg), [95.4s](../episodes/v247-20261221_161454-gcastarter_r01_02_off_line_off_line/screenshots/frame-000001908.jpg); actions: Space ×18.
  - Cause (unknown): not established.

### Visual summary

Gameplay repeatedly accumulated score, then reset to low values, consistent with recurring deaths/restarts; only one explicit title/restart screen is sampled. Space was physically confirmed as requested, and the gameplay screenshots show continued score/lifecycle changes, so repeated Space cannot be labeled as having no visible result. Deterministic metrics: 9 strategic requests/responses, 0 failures/timeouts/invalid responses; latency mean 2.9611390258780577 s, p95/max 4.948826682986692 s. Script validation failures: 3 rejected scripts (dodge_orange_left_300ms, dodge_orange_right_300ms, restart_up); execution failures: 0; discrepancies: none; completed steps: 158. Requested and confirmed physical input signatures match for the listed verified steps, including repeated Space and one ArrowDown+Space input. No submitted strategic scripts are shown as executed. Findings count is exactly 9; average findings length is 81.0 words.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- start_screen: unknown execution 2faad13506b4e? cited
- death_or_restart: unknown execution 2faad13506b4e? cited
- repeating_actions_no_visible_result: unknown execution 2faad13506b4e? cited

### Strategic LLM Memory

- **Average findings length:** 81.0 words across 9 response(s).
- **Useful discoveries:** The earliest finding (1997bd3625384dfcb9835d8a45f32cdf) correctly noted the green line, score/time relationship, blue health pickups, orange hazards, and Arrow-key controls. The later findings retain the central gameplay objective and repeated Space observation. Screenshot evidence supports active gameplay and score progression, while supplied input feedback confirms Space was physically held.
- **Redundant or stale information:** The responses repeatedly restated the same controls and Space ineffectiveness (9e40f7ade0b14a92844cdd1163f42982 through 3bc1571d0e314af5aa022ee26259614f). Claims that the current idle-plus-start strategy works became stale as score resets recurred and later findings themselves recommended dodging. The high-level repeated descriptions did not incorporate the newly sampled score-cycle pattern.
- **Incorrect observations:** Findings claiming Space caused no visible result or had no steering effect are not established by these samples: visible score and lifecycle changes occur throughout repeated Space inputs, and no controlled counterfactual separates Space effects from autonomous gameplay. Claims that orange contact caused the recurring resets are plausible but not directly established by the reviewed screenshots; score reset/particles alone do not prove the cause. Also, several request screenshot IDs in the findings were not among reviewed_screenshot_ids, so those cannot be cited as visually verified.
- **Useful knowledge retained across calls:** Subsequent findings retained the line/score/obstacle model, repeated Space observation, and need to avoid orange blocks (250d370bb8f646c3a017c26898f35e5a onward). Later findings proposed Arrow-key dodges, but the action trace shows none of those strategic scripts executed; only Space repetition and one ArrowDown+Space execution are confirmed. The 300 ms dodge scripts were rejected by validation, not physically tested.
- **Recommended improvements:** Separate directly visible facts from inferred mechanics and causal claims; mark orange-collision deaths as likely unless a screenshot directly establishes contact and lifecycle change. Carry forward score-reset timing and explicit title/restart evidence rather than repeating static mechanics. Track whether a recommended script was merely proposed, rejected, or executed, and compare requested signatures with confirmed physical feedback. Restrict visual claims to reviewed screenshot IDs; summarize repeated actions as result-bearing when score, player, or lifecycle changes are visible.

## asteroid_capitalist — v247-20261221_161454-gcastarter_r02_01_asteroid_capitalist

Duration: 106.28s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~4.8s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~6.7s across 1 interval(s).
- **Approximate state time:** active_gameplay ~101.3s, start_screen ~4.8s.

### Detected problems

- **start_screen 0.2–5.0s (4.8s):** Title/instruction screen before gameplay; repeated Play clicks preceded transition into active gameplay.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [5.0s](../episodes/v247-20261221_161454-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000100.jpg); actions: left mouse ×4, s + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 99.6–106.3s (6.7s):** Trace shows no input after the last sampled screenshot through episode end. At 99.6 gameplay is active (score $80, player/enemies/projectiles visible); this may be intentional waiting, but the endpoint state is not sampled.
  - Screenshots: [99.6s](../episodes/v247-20261221_161454-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001992.jpg), [95.8s](../episodes/v247-20261221_161454-gcastarter_r02_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001916.jpg); actions: left mouse ×14.
  - Cause (unknown): not established.

### Visual summary

Gameplay began after the title screen, scored $150 in the first run, then reset and reached $80 in the second. Long periods of repeated click input yielded flat sampled scores, although player/projectile/lifecycle changes mean these should not be described as having no effect. No menus or final restart screen are visible. Deterministic metrics: 9 strategic findings, average 73 words; mean latency 6.3521 s, p95 8.6290 s, max 8.6290 s. Nine script validations failed (listed aim scripts); execution failures were zero. Requested action signatures cannot be matched to those rejected scripts as confirmed physical inputs: the supplied verified steps instead document repeated left clicks and one 's'+left-click step, all confirmed with no requested/executed discrepancy.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 2cd7fdba64b94de085b80c88717d1f0d4 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 73.0 words across 9 response(s).
- **Useful discoveries:** Response 7fdac46b2dd64f47b0b4d2636787dce7 correctly identified Play, player and enemy presence, score $0, and that shooting is the objective. Response cd662418805747e29839c8e4ba232a46 later correctly recognized score gains and projectiles. Response 9351b632acd6458e8812f60045f1525c correctly describes a restarted run and $20 score. There were 9 findings, averaging 73 words; latency mean 6.3521 s, p95 and max 8.6290 s.
- **Redundant or stale information:** Responses repeatedly carry forward the same generic instruction to aim/fire at red ships (7fdac46b2dd64f47b0b4d2636787dce7, fd51138c72e948ceba81d964dabf7cb8, cd662418805747e29839c8e4ba232a46, a3237c47104840dc8f57872fb997172a). Repeating that while the score is flat offers little new information.
- **Incorrect observations:** The available screenshots are only the 24 listed reviewed IDs; response-request IDs such as :200, :400 and :1800 were not visually supplied and must not be treated as verified. Response f03ac15ae8b949c899be92c9b208089e claims only Play clicks recently, but the intervening trace contains repeated left-click inputs. Response 1e613fe3dac841fd8c97387f4cf4c0e9 says the previous session ended with $150 and no firing, contradicting active firing/projectiles and visible score history. Response 9351b632acd6458e8812f60045f1525c calls repeated Play clicks accepted while the gameplay screenshot is still active; that acceptance is not established by the supplied evidence. Life counts and enemy directions asserted in findings should be treated as image-local estimates, not durable mechanics.
- **Useful knowledge retained across calls:** The later restart finding (1e613fe3dac841fd8c97387f4cf4c0e9) retained the idea of targeting the right-side enemies, but wrongly generalized that earlier gameplay had no firing. The final finding (9351b632acd6458e8812f60045f1525c) retained that firing produces visible shots and score, but repeated Play acceptance is unsupported. Thus some tactical knowledge was retained, but execution-history grounding was inconsistent.
- **Recommended improvements:** Keep each finding tied to the exact submitted screenshot IDs and time window; explicitly flag unavailable request IDs rather than claiming visual inspection. Check the complete trace before describing what actions occurred. Separate observed facts (score, visible projectile/player position, life icons) from causal or directional hypotheses. When score is flat, say 'no sampled score gain' rather than 'no effect' if the player or projectiles change. Retain short durable mechanics, but refresh time-sensitive state and stale run/session claims from the latest reviewed screenshots. Track script validation failures separately from confirmed physical inputs.

## off_line — v247-20261221_161454-gcastarter_r02_02_off_line

Duration: 100.17s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~18.8s across 3 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~13.6s across 2 interval(s).
- **Approximate state time:** active_gameplay ~77.8s, death_or_restart ~18.8s, start_screen ~3.4s.

### Detected problems

- **start_screen 0.2–3.6s (3.4s):** Initial title screen before first gameplay; Space was issued at 0.214 s. This is only an approximate bounded interval.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000004.jpg), [3.6s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000072.jpg); actions: Space, ArrowRight+Space, ArrowUp+Space, ArrowDown+ArrowLeft, idle.
  - Cause (confirmed): Initial screen explicitly prompts Space to start; Space was confirmed physically..
- **death_or_restart 3.6–7.2s (3.6s):** Title/restart screen remains visible at 3.6 s after first active gameplay; restart input follows at 4.053 s.
  - Screenshots: [3.6s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000072.jpg), [7.2s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000144.jpg); actions: Space, ArrowDown+ArrowRight, ArrowRight+Space, ArrowUp.
  - Cause (confirmed): Death/restart state is directly visible; subsequent Space is a restart attempt..
- **death_or_restart 13.8–23.2s (9.4s):** Restart screen visible at 11.0 s and still visible at 13.8 s despite intervening directional actions; score remains 3.
  - Screenshots: [13.8s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000276.jpg), [17.8s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000356.jpg), [23.2s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000464.jpg); actions: ArrowRight, ArrowLeft, idle ×2, Space.
  - Cause (confirmed): Title screen shows press-space-to-start; the cited actions are directional and do not include Space..
- **death_or_restart 46.6–52.4s (5.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [46.6s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000932.jpg), [52.4s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001048.jpg); actions: Space ×2, idle ×2, ArrowLeft+Space.
  - Cause (unknown): not established.
- **no_input_active_gameplay 29.4–36.4s (7.0s):** Long input-free interval includes active play by 34.4 s (score 40), followed by restart screen at 39.6 s. The score increase shows idle play was not without result; death/restart occurred by the later sample.
  - Screenshots: [27.8s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000556.jpg), [34.4s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000688.jpg), [39.6s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000792.jpg); actions: idle ×23, Space ×2, ArrowDown, ArrowUp, ArrowLeft+Space ×2, ArrowRight+Space, ArrowLeft+ArrowUp.
  - Cause (unknown): not established.
- **no_input_active_gameplay 71.8–78.4s (6.6s):** Input-free interval is part of active play; score rises substantially between 70.4 s (2) and 79.6 s (7 after a reset within the gap), so gameplay continued despite no inputs. Neutral waiting is intentional or passive, not an established control failure.
  - Screenshots: [79.6s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001592.jpg), [70.4s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001408.jpg), [74.6s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000001492.jpg); actions: ArrowLeft, ArrowUp+Space, ArrowLeft+Space, Space ×3, ArrowUp, idle ×26.
  - Cause (unknown): not established.
- **other 2.9–2.9s (0.0s):** Strategic model returned 9 of 9 findings; deterministic latency mean 2.910766475911563 s, p95/max 5.512091111973859 s. Execution metrics show 83 completed steps, zero mismatches/failures, and no requested/executed discrepancies. Requested directional/key signatures aligned with confirmed physical input in supplied examples; several neutral/no-key actions are explicitly unconfirmed as physical input. No execution discrepancy is established as a cause of gameplay failure.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r02_02_off_line_off_line/screenshots/frame-000000004.jpg); actions: Space.
  - Cause (unknown): not established.

### Visual summary

The episode begins on a title screen, repeatedly alternates between active runs and visible restart/title screens, and ends in active play. Neutral input intervals sometimes coincide with score gains, so idle play should not be labeled ineffective solely because no keys were sent. Directional input while a restart screen is displayed does not restart it; Space does. Deterministic metrics report 9/9 findings, mean strategic latency 2.910766475911563 s, p95/max 5.512091111973859 s, 83 completed verified steps, and zero execution discrepancies. The initially requested Space, right+Space, down+right, left+Space, and other shown signatures match confirmed physical feedback where explicitly supplied; neutral scripts do not have confirmed physical key feedback. Screenshot-only intervals are approximate.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: cited screenshots do not overlap the problem interval
- repeating_actions_no_visible_result: unknown execution b5c502b4b1e0f0a9 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 75.2 words across 9 response(s).
- **Useful discoveries:** Responses c0670043d596435e9c0ad2d64c26c72c and 451e0eb6698c4971898f330e932fc567 correctly identified the line-survival objective, Space start/restart, arrows for movement, and that idle periods can produce substantial score (14, 40, 47). Response 879e17ed2b4a40be9282d29b4762f114 later improved the observation that the player auto-moves upward and that idle input does not mean the game is paused. The game instructions visible at gga-1:off_line:4 directly support the objective, hazards, and pickups.
- **Redundant or stale information:** The repeated restatement of mechanics and the claim that rapid directional changes cause death recur across responses (c0670043d596435e9c0ad2d64c26c72c, 451e0eb6698c4971898f330e932fc567, 1787b2e1eee5441f8766f85def619734, 820086ba29f741bca8ff7325871579e3) without a demonstrated causal comparison. It should be replaced by concise verified mechanics plus uncertainty about why each run ended. The later 'auto-moves up' observation was a refinement, not proof that all idle actions are safe.
- **Incorrect observations:** The claim that rapid directional changes or combined keys cause death is not directly established by the supplied samples; it is temporal association, not causal proof. Response c0670043d596435e9c0ad2d64c26c72c and later repeats overstate this. Response 451e0eb6698c4971898f330e932fc567's statement that staying idle on the line preserves score needs qualification: the screenshots show large score growth during passive intervals, but also resets/deaths in the broader run. Request screenshots not among reviewed_screenshot_ids were not independently visually verified; only supplied reviewed screenshots support these conclusions.
- **Useful knowledge retained across calls:** The later findings retained Space restart, the line objective, hazards/pickups, and idle/passive scoring from earlier findings; responses 879e17ed2b4a40be9282d29b4762f114 and 861abe6cb55946a3bad4623eda7398f0 continued the auto-movement/passive-play model and reported scores 44 and 46. The deterministic count is 9 findings, average 75.22222222222223 words. The memory did not fully retain uncertainty around the repeated causal claim that directional changes cause death.
- **Recommended improvements:** Store mechanics separately from causal hypotheses. Label observations as visually confirmed, trace-confirmed, or inferred; only claim causality when a directly attributable input and subsequent state change support it. Track title/restart state so directional inputs on a restart screen are not interpreted as active gameplay. For neutral actions, distinguish no physical input from passive game progression, and inspect score, player position, and lifecycle before declaring no result. Restrict screenshot claims to the supplied reviewed IDs and use deterministic latency/execution metrics verbatim.

## asteroid_capitalist — v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist

Duration: 106.80s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~1.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~1.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~92.4s across 3 interval(s).
- **Approximate state time:** active_gameplay ~103.8s, death_or_restart ~1.6s, start_screen ~1.2s.

### Detected problems

- **start_screen 0.2–1.4s (1.2s):** Title screen persisted across two samples despite a confirmed click at the Play location; the game had not yet started. The successful transition is visible by 1.4s.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.8s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000016.jpg), [1.4s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000028.jpg); actions: left mouse, s + left mouse.
  - Cause (unknown): not established.
- **death_or_restart 74.0–75.6s (1.6s):** Gameplay ended at the title/Play screen and was restarted by 75.6s. This is a lifecycle transition, not a start screen, because active gameplay preceded it.
  - Screenshots: [74.0s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001480.jpg), [75.6s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001512.jpg); actions: none recorded.
  - Cause (likely): not established.
- **no_input_active_gameplay 1.4–74.0s (72.6s):** Extended input-free interval while screenshots show active gameplay, enemy ships, and a deteriorating life count; score remained $0. No evidence establishes intentional waiting. A confirmed short fire/move input at the interval's start did not explain the long subsequent inactivity.
  - Screenshots: [1.4s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000028.jpg), [74.0s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001480.jpg), [0.8s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000016.jpg); actions: left mouse ×3, s + left mouse.
  - Cause (unknown): not established.
- **no_input_active_gameplay 86.8–98.6s (11.8s):** No input while screenshots show active gameplay; $20 persisted. This may be intentional waiting, but evidence does not establish intent or a pause/menu state.
  - Screenshots: [86.6s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001732.jpg), [98.8s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001976.jpg), [96.4s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001928.jpg); actions: left mouse ×10.
  - Cause (unknown): not established.
- **no_input_active_gameplay 98.8–106.8s (8.0s):** Input-free active gameplay continued after the last screenshot, with score still $20 at the 100s evaluator sample. No later screenshot establishes a lifecycle change; intent is unknown.
  - Screenshots: [98.8s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001976.jpg), [96.4s](../episodes/v247-20261221_161454-gcastarter_r03_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000001928.jpg); actions: left mouse.
  - Cause (unknown): not established.

### Visual summary

The episode spent most of its first 74 seconds in active gameplay without input; score stayed at $0 while lives fell to one, then gameplay returned to the title screen. After restarting, repeated short click actions preceded a $20 score increase at 84s. Later clicks had no clear sampled result; the score remained $20 through the final screenshot. The trace reports 9 strategic findings, averaging 85.0 words. Strategic latency is mean 6.69386863513177s, p95/max 9.031020884984173s. There were 6 validation failures (the six listed combat scripts), 18 completed verified steps, zero execution failures, and no requested/executed discrepancies. Requested click coordinates in the verified steps matched confirmed physical pixel positions after normalization; the one requested 's'+left action likewise has confirmed physical input.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

### Strategic LLM Memory

- **Average findings length:** 85.0 words across 9 response(s).
- **Useful discoveries:** The first response correctly described the title screen and Play control (response_id 0b2b0c8fb7f4453f8d11d14852d03046); subsequent reviewed gameplay screenshots support enemies, asteroids, the $0 score, and the intended WASD/mouse control instructions. Later evidence confirms $20 at screenshot gga-1:asteroid_capitalist:1680, consistent with the later report that score had increased (response_id 0834c7f8fc994b51a2f5a715941fd50e).
- **Redundant or stale information:** The repeated suggestions to aim/fire at enemies and move right recur while score stays $0 (responses 62c8ead61a8546568c043fd33a1c62cb, 2a252eddaee740ea8d410ebc2dbdd33a, 2a8247a5a24a42edb2a394f83cf791e9, ae002969f8734d9fa5f1cb5cb5d4c921, ad46b8233ad34ffd9f690c924425e19f, 82bf50221442482a8efd4b0de7dead5f). Later, the 80s response's claim of a restart with seven lives is stale relative to the visible title at 74s and the actual restarted gameplay at 75.6s; its general aim/fire advice was repeated (response_id bf1ffb13dbd74f4099ec2b722507b75f).
- **Incorrect observations:** The 10s response claims firing scripts/projectiles and inaccurate aim despite submitted strategic execution history being empty and no reviewed screenshot evidence of those scripts (response_id 2a252eddaee740ea8d410ebc2dbdd33a). The claim that the ship was at bottom-left in the 40s (response_id 2a8247a5a24a42edb2a394f83cf791e9) is not visually verified here because its cited request images were not among reviewed screenshots. The later claim that lives decreased from five to two or three (response_id ad46b8233ad34ffd9f690c924425e19f) is inconsistent with reviewed screenshot gga-1:asteroid_capitalist:1112 showing four icons; the claimed exact locations and aim misses are not established by the reviewed samples. Also, the report of $20 at 90s (response_id 0834c7f8fc994b51a2f5a715941fd50e) was not supported by that response's cited request screenshots, which were not in the reviewed set; $20 is independently visible by 84s at screenshot gga-1:asteroid_capitalist:1680.
- **Useful knowledge retained across calls:** The initial control guidance and objective (use WASD/arrows to move and mouse to aim/shoot) was retained across responses. The score change to $20 was eventually recognized, but repeated reports did not clearly update tactics based on the long no-input period, life loss, or the absence of verified combat executions. Findings count and average length are deterministic: 9 findings, 85.0 words.
- **Recommended improvements:** Separate direct screenshot observations from inference and label unreviewed request screenshots as unverified. Check trace execution history before claiming a script ran or projectiles resulted from it; here submitted strategic execution history is empty and six scripts were validation-rejected. Reassess after every observation: avoid repeatedly recommending the same aim pattern when score is unchanged, distinguish ambient enemy/asteroid movement from player motion, and explicitly call out prolonged no-input intervals. Keep restart-state claims tied to visible lifecycle evidence, and do not infer lives, kills, aim misses, or causal attribution beyond the sampled images and confirmed inputs.

## off_line — v247-20261221_161454-gcastarter_r03_02_off_line

Duration: 100.08s; visual review: `complete`.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.0s across 1 interval(s).
- **Time stuck on death or restart screen:** ~17.5s across 5 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~3.4s across 1 interval(s).
- **Approximate state time:** active_gameplay ~77.4s, death_or_restart ~17.5s, start_screen ~5.0s.

### Detected problems

- **start_screen 0.2–5.2s (5.0s):** Initial title/start screen before gameplay; Space prompt is visible. Space executions were later confirmed, but the supplied sample at 0.2 s remains the start screen.
  - Screenshots: [0.2s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000004.jpg), [5.2s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000104.jpg); actions: Space ×2, ArrowRight+Space, ArrowUp+Space, idle.
  - Cause (unknown): not established.
- **death_or_restart 13.2–16.6s (3.4s):** Active play at 9.8 s is followed by the restart/title screen at 13.2 s, with score 3. The exact transition lies between sampled frames; Space inputs occurred during the interval, so restarting is plausible but exact cause is not directly established.
  - Screenshots: [13.2s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000264.jpg), [16.6s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000332.jpg); actions: Space, ArrowDown+ArrowLeft, ArrowRight ×2, ArrowLeft.
  - Cause (likely): not established.
- **death_or_restart 22.0–26.0s (4.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [22.0s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000440.jpg), [26.0s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000520.jpg); actions: Space, idle, ArrowLeft, ArrowDown, ArrowUp+Space.
  - Cause (unknown): not established.
- **death_or_restart 35.4–40.2s (4.8s):** Gameplay at 30.2 s progresses to a restart screen at 35.4 s (score 12, high score 19), then gameplay resumes by 40.2 s. This is a lifecycle transition; attribution to a particular input is uncertain.
  - Screenshots: [35.4s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000708.jpg), [40.2s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000000804.jpg); actions: idle ×3, ArrowDown+Space, ArrowDown+ArrowLeft.
  - Cause (likely): not established.
- **death_or_restart 54.6–59.6s (5.0s):** Score rises from 62 at 51.2 s to 76 and a title/restart screen at 54.6 s. A death/restart occurred between samples; later gameplay resumes by 59.6 s.
  - Screenshots: [54.6s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001092.jpg), [59.6s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001192.jpg); actions: idle ×2, ArrowUp, ArrowDown, ArrowLeft+Space.
  - Cause (likely): not established.
- **death_or_restart 99.8–100.1s (0.3s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [99.8s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001996.jpg); actions: none recorded.
  - Cause (unknown): not established.
- **no_input_active_gameplay 85.4–88.8s (3.4s):** Trace shows an input-free gap, but the adjacent samples show active gameplay at 80.8 and 91.8 s and intervening score changes; the samples do not establish that the entire gap was ineffective. Other brief gaps are similarly only 1–2.6 s and lack a paired visual interval demonstrating stalled progress. These gaps may be intentional waiting.
  - Screenshots: [85.6s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001712.jpg), [91.8s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001836.jpg), [80.8s](../episodes/v247-20261221_161454-gcastarter_r03_02_off_line_off_line/screenshots/frame-000001616.jpg); actions: idle ×6, ArrowLeft ×4, ArrowDown+ArrowRight, Space ×3, ArrowRight ×2, ArrowRight+ArrowUp, ArrowUp, ArrowDown.
  - Cause (unknown): not established.

### Visual summary

Gameplay repeatedly restarted after short runs, while the strongest observed run reached score 76 by 54.6 s. Movement and score changes are visible in gameplay samples, including through the repeated-action candidate near the end; it should not be labeled ineffective. No menu distinct from the title/restart screen is visible. Strategic metrics are deterministic: 9 requests and 9 responses, 0 failures/timeouts/invalid/unanswered; latency mean 3.316342261581061 s, p95/max 5.271149570005946 s. There was 1 validation failure rejecting move-up-short; execution failures 0; completed 140 steps, and reported requested/executed discrepancies 0. One confirmed step did execute 100 ms against an 80 ms request (e.g. move-up-short), consistent with the deterministic execution metrics; this discrepancy is not itself evidence of an ineffective interval. The supplied signature examples confirm physical inputs for ArrowRight+Space, ArrowDown+ArrowRight, and ArrowUp where listed; empty-key stay/idle signatures explicitly have no confirmed physical input. The trace says strategic findings count 9 and average findings length 89.77777777777777 words. Findings sometimes carried forward the center-line, hazards, and restart observations, but several claims exceeded visual evidence.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution 13e7b89ffde947968a? cited

### Strategic LLM Memory

- **Average findings length:** 89.8 words across 9 response(s).
- **Useful discoveries:** The initial title explicitly says Space starts; arrow keys move; score is time on the line; blue squares increase health and orange squares drain it quickly. These mechanics are supported directly by gga-1:off_line:4. Repeated evidence shows deaths/reset-to-title and resumed play; gga-1:off_line:264, :708, :1092 and :1996 show title/restart screens. Responses 57904c1ec47a44c7a7ef5c916ef4d78e and 30e91c225965491fa6d1ee6a50eedbfd correctly retained key mechanics and hazards.
- **Redundant or stale information:** Responses repeated the same mechanic and objective text across nearly all nine findings, while later requests often rely on unreviewed screenshot IDs. The reviewed set is only the 24 supplied sample IDs; request IDs outside that set cannot support new visual verification. Latency data is already deterministic and should not be duplicated as estimated interpretation.
- **Incorrect observations:** The findings overstate that idle stay-on-line keeps the player centered or causes death: empty-key executions have no confirmed physical input, and the sparse screenshots do not establish that idle itself caused death. The first finding also says combined keys caused quick deaths without establishing causality. Claims that patrol-up-down avoids hazards or keeps the player alive longer are not demonstrated by confirmed physical-input feedback and paired results. Responses 57904c1ec47a44c7a7ef5c916ef4d78e, fa54cf642d864e54a45a172393aaf07c, and c4d90ce3edfd45e6b221820e839e7eab are particularly speculative. The screenshot at 1616 to 1712 does show player displacement during an interval containing confirmed left inputs, so it must not be called no-result repeated input.
- **Useful knowledge retained across calls:** Later findings retained the core rule set and restart behavior across responses 30e91c225965491fa6d1ee6a50eedbfd, fa54cf642d864e54a45a172393aaf07c, and subsequent responses. However, the same unsupported inference about idle-caused death and effective patrol was also retained through response ca8454be3b2747489e51d99326c9762c, showing weak evidence filtering rather than corrected memory.
- **Recommended improvements:** Require each mechanic claim to identify its reviewed screenshot IDs and distinguish explicit on-screen instructions from observed outcomes. Carry forward confidence tags and label hypotheses (e.g. idle death, hazard avoidance, combined-key causality) as unverified until paired screenshots and confirmed physical inputs establish them. Suppress repeated boilerplate; track what is directly known versus stale. The actual response payloads include only the listed reviewed samples, so do not treat additional request screenshot IDs as visual evidence. Use deterministic trace metrics verbatim and do not attribute causal outcomes to input groups that overlap transitions or have only sparse samples.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 3 |
| off_line | 1.06s | N/A | 1.06s | 31 | 2 |
