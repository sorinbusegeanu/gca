# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_174948_r01_01_asteroid_capitalist

Duration: 100.85s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 7.0375262220040895/9.190446847002022/9.190446847002022 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~30.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~64.6s, death_or_restart ~4.8s, start_screen ~30.2s.
- **Trace candidates for visual confirmation:** 4 input-free; 8 repeated-action windows.
- **Strategic LLM latency:** mean 7.0375262220040895; p95 9.190446847002022; max 9.190446847002022 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.2–31.4s (30.2s):** The game remained on its title/start screen through repeated movement/shoot inputs; no active gameplay or score was visible. The interval ends at the next sampled screen showing gameplay.
  - Screenshots: gga-1:asteroid_capitalist:24, gga-1:asteroid_capitalist:108, gga-1:asteroid_capitalist:204, gga-1:asteroid_capitalist:292, gga-1:asteroid_capitalist:372, gga-1:asteroid_capitalist:452, gga-1:asteroid_capitalist:544, gga-1:asteroid_capitalist:628; executed actions: 4affb5d3e42f419c8a8f295c742c0f8a, 2031c21ec4444d33860529224788ac6e, db4b351a9b5944b39e64421845f397ca, 4573ef9905644565bc39c62b65b4edb8, 9235cf7ba7974ec3803fb3e74392c989.
  - Cause (unknown): not established.
- **death_or_restart 96.0–100.8s (4.8s):** The game reaches a completion/result screen showing $540 by 96.0s and remains there at 99.6s; boundary is bounded by the prior active-play sample and next result sample.
  - Screenshots: gga-1:asteroid_capitalist:1920, gga-1:asteroid_capitalist:1992; executed actions: 466d3ab2f550405e953bf024275bb60f, ba3865f859f44ec5bccf29fa5b303fde, 25ce61b0156b47dea62f457402e8d8c6, 1b9a1330f41242c1b3197c373e5cf03d, e717356d955046749aadf01ae2b035b4.
  - Cause (unknown): not established.

### Visual summary

The agent spent roughly the first 35.6 seconds on the title screen despite varied inputs, then entered gameplay and earned $540. Score and gameplay-state changes are visible throughout later play; the result screen appears by 96 seconds. Deterministic metrics report 3/3 strategic responses, mean latency 7.0375262220040895s, p95/max 9.190446847002022s, and zero script validation/execution failures or requested/executed discrepancies.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: unknown execution faa20bb273664f65970c9c9a174e99b3 cited
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

## off_line — gcastarter-20261219_174948_r01_02_off_line

Duration: 100.13s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 7.468464830347027/12.88576842204202/12.88576842204202 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.2s across 1 interval(s).
- **Time stuck on death or restart screen:** ~27.9s across 5 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~4.2s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~68.2s, death_or_restart ~27.9s, start_screen ~3.2s.
- **Trace candidates for visual confirmation:** 17 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 7.468464830347027; p95 12.88576842204202; max 12.88576842204202 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.8–4.0s (3.2s):** Episode begins at the OFF LINE title screen before gameplay starts. Space input is confirmed in the interval; the next sample shows active play.
  - Screenshots: gga-1:off_line:16, gga-1:off_line:80; executed actions: 57bcfa69b648449f9b8031e38fdad778, 6ee3a4827f2e415eb757f08d5f09d66a, b60041071783432fb9ee0c6fdab13fbd, 7b295887081c49568634083d5b0ea862, a08608acb2104b0f95b72da89dc32cd0.
  - Cause (unknown): not established.
- **death_or_restart 16.4–20.6s (4.2s):** A title/restart screen appears after gameplay, before the next sampled active state. It persists across a 3.0-second interval without confirmed physical input; possibly intentional waiting on the restart screen.
  - Screenshots: gga-1:off_line:328, gga-1:off_line:412; executed actions: b9c4e50638a4476cbe4af57697291aef, 1165743df52d48aca5e72fb623835f23, 2b4642aa2dcf4a9cb6d1e3d4149385a2, 8518a6e368cd441693480244ace250a6, 61c4dff4b0344a8cbb13dee2293a6119.
  - Cause (unknown): not established.
- **death_or_restart 30.8–36.0s (5.2s):** Title/restart screen after active gameplay; the next sample shows gameplay again. Inputs during the broader interval include Space and Up; physical input is confirmed, but the exact transition time is only bounded by screenshots.
  - Screenshots: gga-1:off_line:616, gga-1:off_line:720; executed actions: 6e30bc34590b49f7ba1af9e8b12e2852, 00227fd2650848d8be55ae7b0fc879d4, a3249746910047ccb7a5cf2eef75b7fc, 6940f066020f4fb68d37abeeeb1619c8, 678baf90e9744b138d77ff6b3aa8e075.
  - Cause (unknown): not established.
- **death_or_restart 53.8–60.6s (6.8s):** Title/restart screen after gameplay, followed by resumed gameplay. The interval includes repeated Space actions (26 total across 17.41–60.01s), but screenshots show score/player changes elsewhere in that span, so these are not classified as no-result repetition.
  - Screenshots: gga-1:off_line:1076, gga-1:off_line:1212; executed actions: a21fa39d340347b898886b37ed65e438, f6eacecc5af14b768127edd1322ea503, 3afb196b56c64ad7ab96bb83a4440460, acbdcccdca794391b21f71f055d63fb6, ec1c50f7396e40379ab30ed545ba06a9.
  - Cause (unknown): not established.
- **death_or_restart 79.6–90.4s (10.8s):** Title/restart screen after gameplay. Subsequent sampled screens remain in gameplay. Repeated Space actions are recorded in this broader period, but score/player/lifecycle changes are visible; no no-result repetition inferred.
  - Screenshots: gga-1:off_line:1592, gga-1:off_line:1664, gga-1:off_line:1736, gga-1:off_line:1808; executed actions: d09940c2dc5a487f87561a4bd6e1aeab, 9ba1c32585374bb68a3da17826b60589, 561e5424bdbd4562a4d3ae83a7a5bdd5, 7018750f16aa4a07853c854f4ca2eb24, d147dc8a9ac04b8e90264d801e8db4fa.
  - Cause (unknown): not established.
- **death_or_restart 99.2–100.1s (0.9s):** Final sampled state is title/restart screen after gameplay. No further sampled restart is shown before episode end.
  - Screenshots: gga-1:off_line:1984; executed actions: none.
  - Cause (unknown): not established.
- **no_input_active_gameplay 64.4–68.6s (4.2s):** Trace flags a 7-second input-free interval. Endpoint screenshots show active gameplay before and after, but the supplied samples do not establish that gameplay remained active throughout; treat as likely idle/wait rather than confirmed ineffective play.
  - Screenshots: gga-1:off_line:1388, gga-1:off_line:1212, gga-1:off_line:1456; executed actions: 05e6f1a754d14649a98de350e636c085, acbdcccdca794391b21f71f055d63fb6, ec1c50f7396e40379ab30ed545ba06a9, 58f2cb19640e40ba8c131b29e16457d5, 8eb22e3ff6ac4e9dbc58a0ffaa63ba3f, a1404e633f094582ae03e9073c587a1b, 672035eca09d4215961b5313e8f3d34d, fd75fa6d9ad74ecc8d0b9908eb6216fe, ddadbaed657843a3b7ecf4b17d9a8c43, 812f987852284bd38349964022312d6b, e74e1ce515254794a3a1abb33a97977b, 3e6071ba2b434d48862d43d28b937ac3, c11265a083a14ffcbde7feabf6162a33, 2d98e99f70d646babb8a1b2e91f37465, fb3c159e56724076826ede6a84e6c507, efcfbf21eaa145c0bd71d9116eb018e5, b172f09586be43b1afdaf312de1d4c20, 099843fd2ebe4c8182fcc8deec556a7c, 4a506b4b864840d9a70dd1a3fbe7a4b2.
  - Cause (likely): not established.

### Visual summary

Gameplay started from the title screen and repeatedly ended at restart/title screens, with several short runs and score peaks up to high score 19. Inputs were physically confirmed where reported and requested/executed discrepancies were zero. Screenshot samples show score/player/lifecycle changes, so the repeated Space candidate periods are not no-visible-result failures. Deterministic strategic-model latency: 3 requests/responses, mean 7.468464830347027 s, p95/max 12.88576842204202 s; no model errors or script execution failures. No menus are visible.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
