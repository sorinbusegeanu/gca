# Gameplay post-mortem analysis

Trace metrics are deterministic. Visual states and their durations are approximate because they are inferred from sampled screenshots.

## asteroid_capitalist — gcastarter-20261219_181200_r01_01_asteroid_capitalist

Duration: 100.38s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 11.243734223030819/16.360010646050796/16.360010646050796 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~21.8s across 1 interval(s).
- **Time stuck on death or restart screen:** ~6.2s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** no interval identified.
- **Approximate state time from adjacent screenshots:** active_gameplay ~71.4s, death_or_restart ~6.2s, start_screen ~21.8s.
- **Trace candidates for visual confirmation:** 9 input-free; 4 repeated-action windows.
- **Strategic LLM latency:** mean 11.243734223030819; p95 16.360010646050796; max 16.360010646050796 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 1.0–22.8s (21.8s):** Title screen remained visible across the first three samples. The episode began with a title-screen wait; the screen shows a Play button and movement/shooting instructions. No gameplay is visible until the next sample at 22.8s.
  - Screenshots: gga-1:asteroid_capitalist:20, gga-1:asteroid_capitalist:264, gga-1:asteroid_capitalist:368, gga-1:asteroid_capitalist:456; executed actions: 1801c88dd83f4926bff3abbaee91c8ff, ad4bbc2390204cc29ae572a636ad1614, 12c64cf6dcdf43b6bc3e8b6d70fc94aa, 611e233ad51f4fc3a77065ed8d7dcfdb, 7c5b2a862a444b3b9093e6378c03960d.
  - Cause (confirmed): The sampled frames show the title screen and Play button; the supplied executed inputs are left-button and W, not a click on Play..
- **death_or_restart 94.2–100.4s (6.2s):** The game transitions from active play to the completed-round congratulations/replay screen by 94.2s and remains there in the final sample. The 570 earnings are visible; later action groups do not visibly restart gameplay. This is a completion/lifecycle screen, not evidence of death.
  - Screenshots: gga-1:asteroid_capitalist:1884, gga-1:asteroid_capitalist:1996; executed actions: cc581bb759464bd2b45737ec787984c4, a3572df7de584c998a6780d830a1453f, 98004be0ddb54fb5a6c8450020ecfc90, 68aa25f74a9a4fc080ce6dc44d271fe6, 4e317feebb53438fabedffe1c9d18fa2.
  - Cause (unknown): not established.

### Visual summary

The initial samples show a title screen through 18.4s; active gameplay is visible at 22.8s, and score then rises from 0 to 570. Score gains during the extended repeated left-button period rule out labeling that entire period as ineffective. A short early score plateau and a later plateau are visible, but no specific cause is established. The round-complete screen appears by 94.2s and remains through the end. Deterministic trace reports 3/3 strategic responses, mean latency 11.243734223030819s, p95/max 16.360010646050796s, and zero validation/execution failures or requested/executed discrepancies. Supplied action samples confirm physical feedback matching requested signatures for the cited actions; omitted groups prevent assessing every individual input.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change

## off_line — gcastarter-20261219_181200_r01_02_off_line

Duration: 100.14s; visual review: `complete`.

### Trace metrics

Strategic LLM: 3 requests; 3 responses; latency mean/p95/max = 7.33017238798008/10.822398212971166/10.822398212971166 s; failed=0, timeouts=0, invalid=0, unanswered=0.
Scripts/actions: validation failures=0; execution failures=0; confirmed requested/executed discrepancies=0.

### Post-mortem analysis checklist

- **Time stuck on start screen:** ~3.4s across 1 interval(s).
- **Time stuck on death or restart screen:** ~3.8s across 1 interval(s).
- **Time stuck in menus:** no interval identified.
- **Time repeating actions without visible results:** no interval identified.
- **Time without input during active gameplay:** ~2.6s across 1 interval(s).
- **Approximate state time from adjacent screenshots:** active_gameplay ~92.1s, death_or_restart ~3.8s, start_screen ~3.4s.
- **Trace candidates for visual confirmation:** 15 input-free; 3 repeated-action windows.
- **Strategic LLM latency:** mean 7.33017238798008; p95 10.822398212971166; max 10.822398212971166 seconds.
- **Strategic LLM response errors:** failed 0; timeouts 0; invalid 0; unanswered 0.
- **Script execution errors:** validation 0; execution 0; input discrepancies 0.

### Detected problems

- **start_screen 0.8–4.2s (3.4s):** Initial OFF LINE title/instructions screen before the first gameplay sample; Space start prompt is visible and a physical ArrowDown+Space input is recorded before transition into gameplay.
  - Screenshots: gga-1:off_line:16, gga-1:off_line:84; executed actions: 4eddbab80bf740ebb8fdfb56ae431047, f7fbc2e2624145e1a1a64f60d47e40c5, 777e2474960a4adabcaf76ed0984adf3, d7d2bdc9ed014381bf02495d3952050a, 8fefbb015b92431ab04aaefc79501dec.
  - Cause (unknown): not established.
- **death_or_restart 26.0–29.8s (3.8s):** A restart/title screen appears after active play, showing Score 18 and Highscore 18; gameplay resumes by the next screenshot. The exact death instant is bounded by the adjacent samples.
  - Screenshots: gga-1:off_line:520, gga-1:off_line:596; executed actions: 314b0a0de5dc4a2ab5d5c84eccfc5981, a5600fb1779f4393b804c482db859cbc, f0de530d29884f01b3fa39e6115b13fd, 90e9faa14cf3494286cfd047366d60e9, 454e9990b5b746598c9b398a1aafb1e6.
  - Cause (likely): Player left the line and the run ended before the restart screen; title/restart is visible, but the specific death trigger is not established..
- **no_input_active_gameplay 5.2–7.8s (2.6s):** Input-free interval(s) during active play. This appears intentional/neutral waiting rather than a trace failure: no input is reported, but gameplay persists and the later score/player samples change after inputs resume; the sparse screenshots do not establish inactivity as a cause of loss.
  - Screenshots: gga-1:off_line:84, gga-1:off_line:236, gga-1:off_line:16; executed actions: 5075699dad5f45258b0469cc4b60878c, 4eddbab80bf740ebb8fdfb56ae431047, f7fbc2e2624145e1a1a64f60d47e40c5, 777e2474960a4adabcaf76ed0984adf3, 9184eafcc2ff430ca6bf6f11dbfb5a05, a1e051b323b84e538ae96808d5e0374d, d7d2bdc9ed014381bf02495d3952050a, 8fefbb015b92431ab04aaefc79501dec, d7adda92b8804a0e8e2b652c3cf723c4, fe24ec797d624e61a9007fc336854d54, d1dc8abcdb894291a9ab0dc10374e37f, a933608fc75c4546a96a8916355637dd, e8e5babb895e464ba753877952f5ba0e, 40833b714a234c9a9529f2b5b93b26d2, 364ba76dd71f4807938b54889d95a7f3, a58ad4ebf2d142f9abf309ab05d1febe, bc2e5818d7fd4e2b82949861972d9097, 9b38517dafce42aba1e311dc4cd187a7, d1b4b2d8b25e4371a0011fad1a5668ca, 7536ac94782d46ddac5e8419f1b19b2e.
  - Cause (unknown): not established.

### Visual summary

Gameplay repeatedly starts and ends, with the initial title screen, a visible restart/title screen after the first run, and a later new run. No menus are shown. The repeated Space candidate from 9.2–19.0 cannot be labeled ineffective: screenshots and score samples show score/player/lifecycle changes, including a restart and renewed gameplay. The 76.2–88.4 repeated ArrowRight+ArrowUp sequence likewise overlaps visible position and score changes. Many flagged input gaps occur in active gameplay, but no evidence proves they were harmful rather than intentional waiting. Deterministic metrics report 3/3 strategic LLM responses (mean latency 7.330 s, p95/max 10.822 s), no script validation/execution failures, and no requested-versus-executed discrepancies. The supplied action groups show requested and confirmed physical inputs matching where explicitly reported.

### Visual claims excluded by evidence checks

These model claims were omitted because their source references or timestamps did not match the supplied trace:

- repeating_actions_no_visible_result: screenshot or score evidence shows a gameplay-relevant change
