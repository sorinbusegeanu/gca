# Gameplay post-mortem analysis

## asteroid_capitalist — v3226-20261222_164053-gcastarter_r01_01_asteroid_capitalist

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~0.2s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** ~49.6s across 1 interval(s).
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** menu ~49.6s, start_screen ~0.2s.

### Detected problems

- **start_screen 0.2–0.4s (0.2s):** The episode remained on the initial title/PLAY screen throughout the observed interval. Three confirmed left-clicks did not start the game. Inputs requested normalized position [0.2,0.5] and physical feedback confirms pixel position [320,500], which is left of the visible centered PLAY button; this directly establishes a coordinate-target mismatch for these clicks. Subsequent time on the title screen is not active gameplay and should not be counted as a no-input gameplay interval. Score samples remained 0.
  - Screenshots: [0.2s](../episodes/v3226-20261222_164053-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg), [0.4s](../episodes/v3226-20261222_164053-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg); actions: none recorded.
  - Cause (confirmed): The three confirmed clicks landed at (320,500), while the visible PLAY button is centered near (800,625); none targeted the button..
- **menus 0.4–50.0s (49.6s):** Sampled screenshots remained in the menu state.
  - Screenshots: [0.4s](../episodes/v3226-20261222_164053-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg), [0.6s](../episodes/v3226-20261222_164053-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000012.jpg), [0.8s](../episodes/v3226-20261222_164053-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000016.jpg); actions: left mouse ×2.
  - Cause (unknown): not established.

### Visual summary

No active gameplay, death/restart screen, or other menu transition is visible. The title screen persisted for the 50-second episode. Score stayed at 0. Deterministic metrics: 7 strategic requests, 6 responses, 1 unanswered; latency mean 9.936024577356875 s, p95/max 11.210858309990726 s. Script execution had 0 validation failures and 0 execution failures; all 3 verified steps completed with no requested/executed discrepancies. Strategic findings count was 0, so average findings words is null. Eight confirmed input observations are reported; the later interval flagged for visual review is title-screen waiting, not input-free active gameplay.

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Response 642dd6dbd4914a409ca9109ca5e1c2b8 correctly noted the PLAY control and mouse-based start intent. The available screenshots independently verify the title screen and that it remains unchanged.
- **Redundant or stale information:** Responses repeatedly restated that the game was still at the start screen (9e27c7ce1cb14afaa3451d76c3ae5b3e, 507d4168bf19474ca9bd4a92af1c4613, 1fcd1ff71a5347b1a49d900b4652823b, de3160e890aa43bbaf9e3f4e3e68d759, c435dfac2af8406ab6ccb49c12fb679a). They did not add verified state changes or address the recorded clicks. Claims about score-from-kills and continuous fire were unnecessary to diagnosing the visible start-screen stall.
- **Incorrect observations:** The initial response says no gameplay scripts had executed, despite three confirmed left-click executions in the supplied trace (642dd6dbd4914a409ca9109ca5e1c2b8). Later responses assert “no prior attempts” or “previous attempts failed” without consulting available execution history (1fcd1ff71a5347b1a49d900b4652823b; c435dfac2af8406ab6ccb49c12fb679a). The screenshots do show the PLAY button, but these requests reference screenshots 200, 352, 504, 652, and 804, which are absent from reviewed_screenshot_ids; their contents cannot be claimed as visually verified here.
- **Useful knowledge retained across calls:** The later responses retained the broad correct observation that the title/PLAY screen persisted, but did not retain the key execution evidence or diagnose that the clicks were at x=320 rather than the button near screen center. Findings count is deterministically 0; no actionable strategic finding was returned.
- **Recommended improvements:** Make the strategic prompt require comparing the current screenshot ID against reviewed IDs, explicitly mark unreviewed request screenshots as unverified, and reconcile each visible control target with requested coordinates plus confirmed physical-input feedback before saying an attempt failed. Carry forward only concise state and execution facts, then reassess after each click rather than repeating the title-screen description.

## blarglike — v3226-20261222_164053-gcastarter_r01_02_blarglike

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~1.4s across 1 interval(s).
- **Time stuck on death or restart screen:** no interval identified.
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~48.4s, start_screen ~1.4s.

### Detected problems

- **start_screen 0.2–1.6s (1.4s):** Title screen persisted despite attempted ArrowRight and ArrowRight+ArrowUp inputs. The explicit prompt requires any key to begin, but these inputs did not visibly start gameplay before the next sample.
  - Screenshots: [0.2s](../episodes/v3226-20261222_164053-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000004.jpg), [0.6s](../episodes/v3226-20261222_164053-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000012.jpg), [1.2s](../episodes/v3226-20261222_164053-gcastarter_r01_02_blarglike_blarglike/screenshots/frame-000000024.jpg); actions: ArrowRight, ArrowRight+ArrowUp.
  - Cause (confirmed): Movement keys were executed while the screen explicitly requested any key to begin; gameplay did not start until later..

### Visual summary

The game begins on a title screen and transitions into active gameplay after the r key. Early active gameplay is largely input-free and shows no visible score progress. Later ArrowUp inputs are followed by player movement and the only score gain (0 to 1); subsequent movement inputs change player position but do not add score. Empty-input actions in the final stretch do not establish an effective objective action. Deterministic metrics: strategic LLM 2 requests, 0 responses, 1 unanswered, 0 findings, latency count 0 (mean/p95/max unavailable); script execution 24 completed, 0 validation/execution failures, 0 requested/executed discrepancies, with one pending unconfirmed ArrowLeft execution.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: unknown execution 3d769df4bc78409e96ed93d1037787a3 cited
- repeating_actions_no_visible_result: unknown execution 4728278b56f047d3b5f906dfb5e77112 cited

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** The title explicitly asks for any key to begin; ArrowRight did not start it, while the later r execution preceded active gameplay. Repeated ArrowUp executions plausibly correlate with player movement and the sole score increase. Empty-input executions have no confirmed physical input feedback.
- **Redundant or stale information:** No prior strategic findings or memory were supplied, so there is no evidence of retained advice to assess. OCR returned no recognized text, which adds no useful finding beyond direct visual inspection.
- **Incorrect observations:** No strategic LLM findings were returned (deterministic findings_count 0; average_findings_words null), so there are no prior interpretations to label incorrect. The apparent later player movement during empty-input executions is not enough to attribute it to those actions.
- **Useful knowledge retained across calls:** No subsequent strategic response exists to demonstrate knowledge retention; responses list is empty and the two strategic requests yielded zero responses.
- **Recommended improvements:** Ensure strategic requests are harvested or time-bounded so unanswered requests do not leave the evaluation without findings. Include explicit game controls or a start-screen key probe, and require action-correlated evidence before judging repeated movement inputs ineffective. Preserve uncertainty when a score gain or player movement cannot be tied to specific executions.

## cavebots — v3226-20261222_164053-gcastarter_r01_03_cavebots

Duration: 50.00s; visual review: `failed`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** unavailable (visual review did not complete).
- **Time stuck on death or restart screen:** unavailable (visual review did not complete).
- **Time stuck in menus:** unavailable (visual review did not complete).
- **Time repeating actions without visible results:** unavailable (visual review did not complete).
- **Time without input during active gameplay:** unavailable (visual review did not complete).


### Visual summary

RuntimeError: Codex app-server turn/start failed: {'code': -32602, 'data': {'input_error_code': 'input_too_large', 'max_chars': 1048576, 'actual_chars': 1251332}, 'message': 'Input exceeds the maximum length of 1048576 characters.'}

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Unavailable.
- **Redundant or stale information:** Unavailable.
- **Incorrect observations:** Unavailable.
- **Useful knowledge retained across calls:** Unavailable.
- **Recommended improvements:** Unavailable.

## off_line — v3226-20261222_164053-gcastarter_r01_04_off_line

Duration: 50.00s; visual review: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

Detected 0 explicit OCR failure-message assessment(s).
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** ~5.0s across 2 interval(s).
- **Time stuck on death or restart screen:** ~12.4s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time:** active_gameplay ~32.4s, death_or_restart ~12.4s, start_screen ~5.0s.

### Detected problems

- **start_screen 0.2–2.8s (2.6s):** Initial title screen; Space at execution 210099d80a444b3ca6c79f5a2c91ffa4 transitions into play by screenshot 56.
  - Screenshots: [0.2s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000004.jpg), [2.8s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000056.jpg); actions: Space, ArrowDown+ArrowRight ×3.
  - Cause (confirmed): Space starts the game..
- **start_screen 5.0–7.4s (2.4s):** Sampled screenshots remained in the start screen state.
  - Screenshots: [5.0s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000100.jpg), [7.4s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000148.jpg); actions: ArrowLeft+ArrowUp ×2, Space, ArrowUp.
  - Cause (unknown): not established.
- **death_or_restart 10.8–13.2s (2.4s):** Title/restart screen at score 15; gameplay resumes by screenshot 264 after a Space input.
  - Screenshots: [10.8s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000216.jpg), [13.2s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000264.jpg); actions: Space, ArrowDown+ArrowLeft ×3.
  - Cause (likely): not established.
- **death_or_restart 30.4–35.2s (4.8s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [30.4s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000608.jpg), [32.6s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000652.jpg), [35.2s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000704.jpg); actions: ArrowDown+ArrowLeft ×2, ArrowDown+ArrowRight, ArrowLeft ×2.
  - Cause (unknown): not established.
- **death_or_restart 38.8–41.0s (2.2s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [38.8s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000776.jpg), [41.0s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000820.jpg); actions: Space, ArrowRight ×3.
  - Cause (unknown): not established.
- **death_or_restart 45.0–48.0s (3.0s):** Sampled screenshots remained in the death or restart state.
  - Screenshots: [45.0s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000900.jpg), [48.0s](../episodes/v3226-20261222_164053-gcastarter_r01_04_off_line_off_line/screenshots/frame-000000960.jpg); actions: ArrowLeft+ArrowUp ×4.
  - Cause (unknown): not established.

### Visual summary

The run alternates active play with repeated title/restart screens; it reaches score 24 by 49.8s. A long deliberate no-input interval at 21–24.2s occurs during active play, with score rising while the player appears to stay on the line. Repeated ArrowRight inputs around 40.17–41.74s do not increase score. Metrics: strategic LLM requests 5, responses 0, latency count 0 with mean/p95/max null; one unanswered request. Script validation/execution failures 0, 95 completed steps and no requested/executed discrepancies. One step is pending/unconfirmed; do not count it as confirmed physical feedback. OCR found no text regions or explicit failure assessments. Deterministic findings_count is 0, average_findings_words is null; no strategic findings were returned, so no prior-versus-later finding retention can be assessed.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- no_input_active_gameplay: unknown execution 22524265bdd3469bad0646ded2e848c9 cited
- death_or_restart: unknown execution a558ac2db35d486c93dcfddeedec7e57 cited
- death_or_restart: execution 9f115f098f694a78b96e02f4056ad415 falls outside the problem interval
- repeating_actions_no_visible_result: a change plausibly caused by a cited execution is visible

### Strategic LLM Memory

- **Average findings length:** unavailable across 0 response(s).
- **Useful discoveries:** Reviewed screenshot evidence supports repeated title/restart intervals and active-play returns. Score rises during some inputs and during deliberate idle, so score alone cannot establish that actions caused progress. OCR had no recognized text regions; deterministic metrics show no script failures and no strategic findings.
- **Redundant or stale information:** No prior strategic findings or memory content was supplied; there is no prior observation to label redundant or stale. The large repeated OCR execution listings add no independent visual evidence beyond the supplied screenshot samples.
- **Incorrect observations:** Do not treat screenshots 100, 216, 608, 652, 776, or 900 as initial start screens: they follow active gameplay and show title/restart state. A score increase during idle is passive and does not imply effective input. No causal failure message or reason for deaths was established.
- **Useful knowledge retained across calls:** No strategic LLM responses were returned, so retained knowledge across responses cannot be assessed. No findings were returned (deterministic count 0; average word count null).
- **Recommended improvements:** Keep lifecycle labeling anchored to prior active samples; bound intervals with adjacent screenshot times. For repeated inputs, assess objective-relevant changes rather than score alone, and report uncertainty when player displacement or intent is ambiguous. Preserve requested-versus-confirmed physical input distinctions and the exact deterministic latency/failure metrics.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 32.00s | N/A | 32.00s | 1 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 1.71s | N/A | 1.71s | 9 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 107 | 0 | 0 | 0 | 0 |
| blarglike | 205 | 0 | 0 | 0 | 0 |
| cavebots | 234 | 0 | 0 | 0 | 0 |
| off_line | 234 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments and measurement effectiveness

Percentages by outcome use assessed executions; coverage uses eligible execution IDs.

| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/21 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/114 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/82 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| cavebots | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

A03 outcome labels are inferences; directly reviewed means exact execution and observation references passed validation.

| Game | Directly reviewed | Inferred outcomes | No visual evidence | Unreviewed | Invalid references | Ambiguous references |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, script, execution, physical evidence and A03 outcome.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 0 | N/A | N/A | N/A | N/A |
| cavebots | 0 | N/A | N/A | N/A | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0293 | 0.0329 | 0.0329 | 7 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0001 | 0.0002 | 0.0002 | 7 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0295 | 0.0333 | 0.0333 | 7 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0000 | 0.0001 | 107 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 6 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.1457 | 0.4101 | 0.6224 | 107 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0410 | 1.4226 | 1.4226 | 6 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 2.0000 | 3.0000 | 107 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0013 | 0.0106 | 107 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0737 | 11.4525 | 11.4525 | 6 |
| asteroid_capitalist | Strategic inference duration (P10) | 9.7188 | 11.4229 | 11.4229 | 6 |
| asteroid_capitalist | Total strategic request duration (P11) | 9.7474 | 11.4538 | 11.4538 | 6 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 99.7347 | 104.8550 | 226.0571 | 209 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 100.6486 | 112.0837 | 226.0571 | 107 |
| asteroid_capitalist | PP-OCR worker thread CPU utilization (P12_ppocr_worker_thread) | 99.0168 | 100.1286 | 100.6739 | 102 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 6 | 6 |
| asteroid_capitalist | Delayed `9e27c7ce1cb14afaa3451d76c3ae5b3e`: 11.452s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0001, P03=0.0295, P04=0.0000, P05=0.0000, P06=0.3711, P07=0.0000, P08=2.0000, P08_processing_duration=0.0002, P09=11.4525, P10=9.5597, P11=9.5892, P12=98.7190, P12_agent_process=98.7190, P12_ppocr_worker_thread=99.7347 | 1 |
| asteroid_capitalist | Delayed `de3160e890aa43bbaf9e3f4e3e68d759`: 10.893s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0001, P03=0.0275, P04=0.0001, P05=0.0000, P06=0.1706, P07=0.0651, P08=2.0000, P08_processing_duration=0.0003, P09=10.8928, P10=9.1749, P11=9.2024, P12=101.2622, P12_agent_process=101.2622, P12_ppocr_worker_thread=98.9767 | 1 |
| asteroid_capitalist | Delayed `1fcd1ff71a5347b1a49d900b4652823b`: 10.099s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0001, P03=0.0333, P04=0.0000, P05=0.0000, P06=0.0825, P07=0.0651, P08=2.0000, P08_processing_duration=0.0002, P09=10.0987, P10=10.8653, P11=10.8986, P12=101.3174, P12_agent_process=101.3174, P12_ppocr_worker_thread=99.4281 | 1 |
| asteroid_capitalist | Delayed `c435dfac2af8406ab6ccb49c12fb679a`: 10.049s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0001, P03=0.0312, P04=0.0000, P05=0.0000, P06=0.1304, P07=0.0170, P08=2.0000, P08_processing_duration=0.0003, P09=10.0486, P10=9.0817, P11=9.1129, P12=101.1318, P12_agent_process=101.1318, P12_ppocr_worker_thread=99.5076 | 1 |
| asteroid_capitalist | Delayed `507d4168bf19474ca9bd4a92af1c4613`: 10.031s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0002, P03=0.0276, P04=0.0000, P05=0.0000, P06=0.0928, P07=0.0029, P08=3.0000, P08_processing_duration=0.0005, P09=10.0311, P10=9.8780, P11=9.9055, P12=101.9926, P12_agent_process=101.9926, P12_ppocr_worker_thread=99.6736 | 1 |
| asteroid_capitalist | Delayed `7b5f21e769144f6e98f7a60b1a4de4ab`: 10.026s vs 10.000s | N/A | N/A | P01=0.0248, P02=0.0001, P03=0.0252, P04=0.0000, P06=0.0944, P08=2.0000, P08_processing_duration=0.0002, P09=10.0262, P12=107.2955, P12_agent_process=107.2955, P12_ppocr_worker_thread=99.3620 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.1459 | 0.2530 | 0.2530 | 2 |
| blarglike | Strategic prompt construction (P02) | 0.0005 | 0.0009 | 0.0009 | 2 |
| blarglike | Scheduled to inference submission (P03) | 0.1468 | 0.2543 | 0.2543 | 2 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0003 | 0.0033 | 205 |
| blarglike | Gameplay callback duration (P06) | 0.0367 | 0.1282 | 0.1959 | 205 |
| blarglike | Event loop scheduling delay (P07) | 0.0000 | 0.0000 | 0.0000 | 1 |
| blarglike | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 205 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0002 | 0.0007 | 0.0037 | 205 |
| blarglike | Strategic request interval (P09) | 16.9102 | 16.9102 | 16.9102 | 1 |
| blarglike | Strategic inference duration (P10) | 16.6558 | 16.6558 | 16.6558 | 1 |
| blarglike | Total strategic request duration (P11) | 16.6952 | 16.6952 | 16.6952 | 1 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 100.0831 | 115.3004 | 203.1394 | 405 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 103.2933 | 193.8558 | 203.1394 | 205 |
| blarglike | PP-OCR worker thread CPU utilization (P12_ppocr_worker_thread) | 99.5960 | 100.0482 | 101.1978 | 200 |
| blarglike | Delayed strategic requests | N/A | N/A | 1 | 1 |
| blarglike | Delayed `e24d38a21e7940ba9e1ea72a26173c92`: 16.910s vs 10.000s | N/A | N/A | P01=0.2530, P02=0.0009, P03=0.2543, P04=0.0000, P06=0.1020, P07=0.0000, P08=1.0000, P08_processing_duration=0.0003, P09=16.9102, P12=102.9894, P12_agent_process=102.9894, P12_ppocr_worker_thread=99.8271 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.2722 | 0.2722 | 0.2722 | 1 |
| cavebots | Strategic prompt construction (P02) | 0.0024 | 0.0024 | 0.0024 | 1 |
| cavebots | Scheduled to inference submission (P03) | 0.3173 | 0.3173 | 0.3173 | 1 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0012 | 0.0041 | 234 |
| cavebots | Gameplay callback duration (P06) | 0.0635 | 0.1124 | 0.1510 | 234 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 234 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0002 | 0.0007 | 0.0056 | 234 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 99.9337 | 198.3207 | 230.3631 | 460 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.3648 | 200.8904 | 230.3631 | 234 |
| cavebots | PP-OCR worker thread CPU utilization (P12_ppocr_worker_thread) | 99.1621 | 100.0199 | 105.1844 | 226 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0004 | 0.0004 | 5 |
| off_line | Strategic prompt construction (P02) | 0.0005 | 0.0008 | 0.0008 | 5 |
| off_line | Scheduled to inference submission (P03) | 0.0011 | 0.0013 | 0.0013 | 5 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0005 | 0.0017 | 234 |
| off_line | Gameplay callback duration (P06) | 0.0424 | 0.1243 | 0.1645 | 234 |
| off_line | Event loop scheduling delay (P07) | 10.0968 | 23.1390 | 23.1390 | 4 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 234 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0002 | 0.0008 | 0.0015 | 234 |
| off_line | Strategic request interval (P09) | 9.8765 | 23.3897 | 23.3897 | 4 |
| off_line | Strategic inference duration (P10) | 8.1988 | 23.2272 | 23.2272 | 4 |
| off_line | Total strategic request duration (P11) | 8.1999 | 23.2285 | 23.2285 | 4 |
| off_line | Agent/OCR worker CPU utilization (P12) | 100.6290 | 130.6710 | 444.0211 | 457 |
| off_line | Agent process CPU utilization (P12_agent_process) | 103.7878 | 243.8403 | 444.0211 | 234 |
| off_line | PP-OCR worker thread CPU utilization (P12_ppocr_worker_thread) | 99.2190 | 100.3434 | 103.1003 | 223 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `408b4b2d40ca4fb499e4c43487ded0a8`: 23.390s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0001, P03=0.0008, P04=0.0000, P06=0.0705, P07=23.1390, P08=2.0000, P08_processing_duration=0.0002, P09=23.3897, P10=6.0147, P11=6.0155, P12=101.2250, P12_agent_process=101.2250, P12_ppocr_worker_thread=99.6306 | 1 |
| off_line | Delayed `2dd5ba892cac4dbca4389875c072f994`: 10.003s vs 10.000s | N/A | N/A | P01=0.0003, P02=0.0005, P03=0.0011, P04=0.0002, P06=0.0320, P08=2.0000, P08_processing_duration=0.0001, P09=10.0026, P12=97.7936, P12_agent_process=97.7936, P12_ppocr_worker_thread=99.7765 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
