# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_182046_r01_01_asteroid_capitalist

Duration: 100.33s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 9.306780370689617/10.030464704032056/10.030464704032056 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~5.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~4.6s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~1.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~88.9s, death_or_restart ~4.6s, start_screen ~5.8s.
- **Trace candidates for visual confirmation:** 3 input-free; 7 repeated-action windows.
- **Strategic LLM latency:** mean 9.306780370689617; p95 10.030464704032056; max 10.030464704032056 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–6.8s (5.8s):** Title/instructions screen was present before gameplay began. A left input is confirmed during this sample interval, but title screen is still shown.
  - Screenshots: gga-1:asteroid_capitalist:20, gga-1:asteroid_capitalist:136; executed actions: e09899f834b447e68fc50da084665ca8, 615ac75afc614827b97a38bf7fc7491c, f087055c989e4a05ae1c900be7faac46, bf7d2fec59c74bd39f139e9e83ce315c, c4812e9c07134167addf093f34d5ccd0.
  - Cause (unknown): not established.
- **death_or_restart 83.8–88.4s (4.6s):** At 83.8s the score has reset from 530 to 0 and the lives have returned, indicating a death/restart lifecycle transition between the adjacent samples. The next sample shows continued active play, not a restart/title menu.
  - Screenshots: gga-1:asteroid_capitalist:1676, gga-1:asteroid_capitalist:1768; executed actions: 0982831b7ee2439ab84711db2898438e, 3cd5befddd2b4ddcbc7896f44b25c8b7, bed9fd4e92c243868f56d6692bc9144b, fa1d82a45c2348e487df1d4a48ca6cdb, e5ecd8ad16fc484aabec817aff3a4788.
  - Cause (likely): not established.
- **no_input_active_gameplay 80.0–81.6s (1.6s):** Trace flags an input-free gap during active gameplay, bounded by active-gameplay screenshots at 78.2s and 83.8s. The later score/life reset shows a lifecycle change in the broader interval; no evidence establishes that this input-free period caused it or whether waiting was intentional.
  - Screenshots: gga-1:asteroid_capitalist:1564, gga-1:asteroid_capitalist:1676; executed actions: bfec102aee2d4725be6f4514a115f364, 4ab089680db849799dd7dba2b666a3f3, de2bd29b1d33446fa655501cb1229b67, 6d473c5f64834dfe917b1e2984218a4f, b0b9aa2a36204decaf97e591689fc9eb, 6049370a3b604cd6ad7f7498d69d41b2, f4e64425b5a343f9960b29c939ca84ec, 036b3c381dd749ae840af4b25dae9d38, 63457a6dd1974f60b33ee8de124476a2, 289aa146b5de4627a68dca2748f9cc21, 8bf0893eee2044a9b5f899e8a5307a2b, 438b558a579844c9bc6ef72102093f73, 2b5c97c813714875a393f92cf1941b03, 4b21a4396d8040ac85781d1e95112d60, 6f57ecc3fdf3470591b95156f39799ef, 40a4503cd3a94846ac4b0ba26b5539c2, 43d7d4e038454cef97016dc298b42ccb, 0982831b7ee2439ab84711db2898438e, 3cd5befddd2b4ddcbc7896f44b25c8b7, bed9fd4e92c243868f56d6692bc9144b, d50ad5415fca4f418cb5fca1e2aa51ad, cae9c6503ae047398b8d918ecd9d735e, f7a800880034418c9cbf4e3f64192897.
  - Cause (unknown): not established.

### Visual summary

The title screen appears at the first sample; active gameplay follows. Score rises substantially through 78.2s, then a reset to zero with restored lives indicates death/restart by 83.8s. The run resumes and reaches 70 by 99.8s. Several screenshot-bounded score plateaus occur despite repeated left inputs; gains elsewhere prevent labeling the full repetitive-action candidates as wholly resultless. Deterministic trace reports 3/3 strategic responses, mean latency 9.306780370689617s, p95/max 10.030464704032056s, and no validation/execution failures or requested-versus-executed discrepancies. Confirmed physical feedback matches requested left-button and keyboard signatures where shown; no discrepancies are reported.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

## off_line — gcastarter-20261219_182046_r01_02_off_line

Duration: 100.12s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 7.587238707346842/9.192366644041613/9.192366644041613 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~20.1s across 4 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.2s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~75.8s, death_or_restart ~20.1s, start_screen ~3.4s.
- **Trace candidates for visual confirmation:** 17 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 7.587238707346842; p95 9.192366644041613; max 9.192366644041613 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.8–4.2s (3.4s):** Initial title screen prompts Space to start; the action record shows ArrowDown+Space but screen still displays the start prompt at the sample.
  - Screenshots: gga-1:off_line:16, gga-1:off_line:84; executed actions: 0df1a0ff58674387bf55bba0f222e909, 78915e0f69344bde97f76eef8a23e116, 36b44ba2bff84b3b84b02c74360f7cca, fc7dd07feae14f4bb64f78e640b11d54, 98de2aea6f184a60bc125307cb9b688c.
  - Cause (unknown): not established.
- **death_or_restart 22.0–29.0s (7.0s):** Restart/title screen observed at 22.0s after score 18 gameplay, followed by resumed active play by 29.0s. Bounds are adjacent samples.
  - Screenshots: gga-1:off_line:440, gga-1:off_line:580; executed actions: 00329beaaedc4bc3bce29b3578010f85, fd7662c9fb5e410a94de9a2b9af4e7f0, b4a162e5b9134c8cb30534539701170e, d8cab83b5be04d5bb83421025b57ea18, d239a50731c64ae0946fe662defd02a6.
  - Cause (likely): not established.
- **death_or_restart 32.6–38.6s (6.0s):** Restart/title screen at 32.6s; active gameplay resumes by 38.6s.
  - Screenshots: gga-1:off_line:652, gga-1:off_line:772; executed actions: 34835272c36048e8bce76d9be791008c, ba80116bc22140fd8647557ea590062d, fc66e4c170a7454d88f3c100833b7b38, d2f708becd9848e88fbf9e6b6b0747e8, e6dd9a1b9f804171903302dce289bfa4.
  - Cause (likely): not established.
- **death_or_restart 89.4–94.8s (5.4s):** Restart/title screen observed at 89.4s; active gameplay is visible again at 94.8s.
  - Screenshots: gga-1:off_line:1788, gga-1:off_line:1896; executed actions: 66d216bc11784948b67c7cbd438dcfb0, e15cc93a240b4bd793443762e0d376a9, 3203b7fee5bf40dab7b0bd976ce2833c, 3336365f72d94ff0bec22745d21cb223, bcdda265927d4925903ff99b641e0028.
  - Cause (likely): not established.
- **death_or_restart 98.4–100.1s (1.7s):** Restart/title screen observed at 98.4s and remains the final sampled state.
  - Screenshots: gga-1:off_line:1968; executed actions: none.
  - Cause (likely): not established.
- **no_input_active_gameplay 63.8–66.0s (2.2s):** Input-free while gameplay is likely still active: the player is on/near the line at the adjacent screenshots. This may be intentional waiting; no evidence establishes intent.
  - Screenshots: gga-1:off_line:1256, gga-1:off_line:1344, gga-1:off_line:1420; executed actions: f1c8834398e94e8085595c5007c8b7f2, 4c5b04c1247e41d69578ce1becb2f856, 8e90a5ff1670452db09c9dbd453d7eaf, 970cca7967ad46ea8ea6da9112374112, b230f23f9c604bb19e19b0205bc21c14, 968b5e1c4e034c0887b7fb59eb71c868, 23ba6bc05f4b4b25862768de714340ae, e62afb559ba34afa819d4cdf072daec2, ef9dd2d3cc7d438d82519f8da0185d9c, b5f6f51cc1984e5787efccaf49a42042, 39713506c24a4377a10f8ecc1600bb7e, f7efaa5866fb4f0da3463bbde0d31961, edcfd5b2b1f047d6aabdae7c5360b000, 322dbb59f9834b05a60ec96e8041694f, 57340b22fa714e6fb2be8c510003fa6e, e2d8ea08d3034256889c16a3698e238c, 09484cba873a4bdd9d51ed07e4e09bf2, 746fff03e2c34f1cb0fb7838e7da8796, bde32b4ca908462795fb20372697b9f6, 40301b7220574075ad410b2459f2f84f, 419d742e5d604cc2a8b2dade972470ba.
  - Cause (unknown): not established.

### Visual summary

Gameplay repeatedly starts, ends, and restarts; several restart screens are sampled. Deterministic metrics report 3/3 strategic LLM responses, mean latency 7.587s, p95 9.192s, max 9.192s; zero script failures or requested/executed discrepancies. Confirmed physical-input feedback is present for reported key actions. Score samples show progress and resets, so repeated Space/ArrowLeft periods cannot be called actionless/no-result. Some input-free gaps fall amid active play, but intention cannot be determined.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
