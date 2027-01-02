# GCA standard benchmark results

GCA Starter uses its own version namespace: `V1.0-GCA-Starter` is the pre-M01
baseline, `V1.1-GCA-Starter` adds M01 reasoning memory, and `V1.1.1-GCA-Starter`
adds model response latency reporting. `V1.1.2-GCA-Starter` fixes tokenizer-based
memory accounting, parsed no-action reasoning retention, and episode CPU suppression
reset. `V1.1.3-GCA-Starter` adds timestamped game-start output. `V1.1.4-GCA-Starter`
fixes official-runtime metric collection and start-message delivery. `V1.1.5-GCA-Starter`
adds the overall normalized score line after per-game scores. `V1.1.6-GCA-Starter`
shortens game-start timestamps to `HH:MM:SS`. `V1.2.0-GCA-Starter` adds the optional
`--use-agent57` score-driven strategy controller, disabled by default.
`V1.2.1-GCA-Starter` adds opt-in `--debug` asynchronous raw prompt/answer dumps,
copied under the run's `abti/` directory with a plain stdout transcript.
`V1.2.2-GCA-Starter` adds `--duration SECONDS`, applied separately to each game
(default 300). Through V2.0.48, Starter artifacts used
`data/experiments/GCA-Starter/Vx.y[.z]/<run-id>/`. Starting with V2.0.49,
each run is written directly to `data/experiments/<run-id>/`; old run paths
remain unchanged.
`V1.3.0-GCA-Starter` extends opt-in `--debug` with asynchronous correlated
screenshots, inference and score-extraction evidence, post-run execution/evaluator
events, and the separate `python -m tools.gcastarter_analysis` offline analyzer.
`V1.3.1-GCA-Starter` copies those raw debug directories and `sysout.md` directly
to the ABTI run directory without creating a ZIP. `V1.4.0-GCA-Starter` uses only
Qwen3.5-0.8B through the OpenAI-compatible endpoint, with structured JSON output,
disabled thinking, validated controls and confirmed JSON action history.
`V1.4.1-GCA-Starter` improves optional Agent57 score extraction with game-specific
rules, structured JSON output and valid null-score abstention. `V1.4.2-GCA-Starter`
uses normalized absolute Qwen mouse coordinates and positions the cursor before
mouse-button actions. `V1.4.3-GCA-Starter` omits mouse coordinates when both axes
are null, preserving cursor position for keyboard-only actions. V1.4.3 gameplay
score remains unvalidated until a standard benchmark is run. `V1.4.4-GCA-Starter`
constrains Qwen's action schema to available controls and emits scroll only once
per action. V1.4.4 gameplay score remains unvalidated until benchmarked.
`V1.4.5-GCA-Starter` includes Qwen response latency samples from official runtime
traces for the P99 summary. V1.4.5 gameplay score remains unvalidated until
benchmarking. `V1.4.6-GCA-Starter` expands opt-in debug events to cover the full
Agent57 learning loop. V1.4.6 gameplay score remains unvalidated until
benchmarking.
`V1.4.7-GCA-Starter` uses authoritative game rules in gameplay and score prompts,
and includes normalized lifecycle controls throughout the Qwen action path.
V1.4.7 gameplay score remains unvalidated until benchmarking.
`V1.4.8-GCA-Starter` restores signed relative Qwen mouse movement, applying the
converted movement once per action window and serializing confirmed actions with
relative deltas. V1.4.8 gameplay score remains unvalidated until benchmarking.
Historical global-version rows remain unchanged.

The active GCA Starter code/profile is `V2.0.33-GCA-Starter`, which retains the
V2.0.0 CPU script library and 30-second asynchronous strategic LLM cycle, fixes
official-runtime P95 extraction for strategic script responses, and adds a
trace-backed, GPT-6-Luna medium post-mortem after each evaluation. V2.0.0's two-game
100-second fast evaluation scored 0.070790 aggregate (Asteroid Capitalist 550 /
0.095486; Off Line 36 / 0.046095), with three strategic model calls per game and
no execution errors or decision timeouts. This is a short run, so it is excluded
from the comparable four-game benchmark table below. See
`docs/archive/experiments/GCA-Starter-V2.0.0-strategic-script-fast-eval.md`.
V2.0.28 contains targeted lifecycle, execution-feedback, standard script-pool
and FastEval5 completeness corrections. V2.0.29 adds the reasoning-effort CLI
option for the selected backend. V2.0.30 fixes script-consolidation validation for described library
entries. V2.0.31 supports Qwen4 reasoning `off` and `xhigh`. V2.0.32 adds
configurable strategic LLM call frequency, defaulting to 10 seconds. V2.0.33
compresses strategic prompt text and bounds its catalogue and findings. Gameplay
scores for these versions are unvalidated.
V2.0.2's post-mortem integration was exercised in a two-game 100-second fast
evaluation, which scored 0.059039 aggregate. V2.0.3 copies `results.md`, `sysout.md`
and `postmortem.md` into the ABTI run mirror. V2.0.4 changes lifecycle stagnation
detection and achieved 0.061003 aggregate in a 100-second fast evaluation
(Asteroid Capitalist 0.098958; Off Line 0.023047). The new screenshot-grounded
normalized start-button probe in V2.0.5 achieved 0.068414 aggregate (Asteroid
Capitalist 0.092014; Off Line 0.044814). Its post-mortem measured the Asteroid
start-screen interval at 5.8s, down from 21.8s in V2.0.4. Fast-eval scores are not
comparable to the standard four-game benchmark. Post-mortem requests do not
contribute to gameplay model-call totals.
V2.0.6 prioritizes documented lifecycle keys during CPU stagnant-screen recovery;
its two-game 100-second fast-eval scored 0.118057 (Asteroid Capitalist 0.133681;
Off Line 0.102433). The Off Line restart-screen estimate fell from 20.1s in V2.0.5
to 4.2s. This short fast-eval is not comparable to the standard four-game
benchmark.
V2.0.7 adds an advisory cross-game script-consolidation report after the
post-mortem, backed by a persistent canonical library of 129 CPU seed and recovery
scripts. Confirmed physical executions and nearby screenshots ground candidate
recommendations; no library changes are automated. Reporting changes were
regression-tested without a gameplay benchmark, so score impact is unvalidated.
V2.0.8 adds optional Qwen3.8 strategic inference through the local OpenAI-compatible
endpoint; Codex app-server remains the default. The new backend was regression-tested
but not benchmarked, so its gameplay score impact is unvalidated. Post-mortem and
script-consolidation calls continue to use GPT-6-Luna via Codex app-server.
V2.0.9 gives each consolidation candidate an explicit retain/do-not-retain decision
and serializes only retained scripts. A report may now recommend zero scripts. It
also corrects the V2.0.7 report to show zero retained scripts from that run. This
reporting correction has no gameplay benchmark evidence.
V2.0.10 adds an opt-in gameplay-strategy prompt for the existing V2 script agent;
V1 remains the default. Its matched two-game 100-second fast evaluation scored
0.058280 versus 0.097495 for the retained V2.0.7 prompt-V1 reference (Asteroid
Capitalist 0.053819 vs 0.098958; Off Line 0.062740 vs 0.096031). This is a
single short-run regression signal, not a standard benchmark result or causal
proof. See `docs/archive/experiments/GCA-Starter-V2.0.10-strategy-prompt.md`.
V2.0.11 added visual title-screen recovery but its 60-second Off Line diagnostic
revealed a transition-verification defect. V2.0.12 correlated transitions with
issued lifecycle scripts, and V2.0.13 confirmed start at 2.0s and recovered from
one restart at 10.0s in a 60-second Off Line diagnostic. The same run needed about
21 seconds to recover from a later restart and did not recover from its final
restart before the episode ended (raw score 15; normalized 0.019206). V2.0.14
adds the script-arbitration evidence to ABTI lifecycle capability health. These
single-game diagnostic scores do not establish a gameplay improvement; the
standard benchmark was not run. See
`docs/archive/experiments/GCA-Starter-V2.0.14-lifecycle-recovery.md`.
V2.0.15 adds the opt-in `--qwen4` strategic backend for Strata's local
`qwen4-35b-a3b-ultra` endpoint at `http://127.0.0.1:8080/v1`. The existing
`--qwen3.8` option remains available. The endpoint model-list preflight and CLI
regressions pass; no gameplay benchmark was run, so score impact is unvalidated.
See `docs/archive/experiments/GCA-Starter-V2.0.15-qwen4-strata.md`.
V2.0.16 preserves pending strategic scripts across lifecycle recovery and adds
validated LLM start/restart recommendations. Recovery has a 10-second default
bound and returns arbitration to script selection after timeout. Targeted
regressions pass; no gameplay benchmark was run, so score impact is unvalidated.
See `docs/archive/experiments/GCA-Starter-V2.0.16-lifecycle-recovery.md`.
V2.0.17 schedules strategic calls every 10 seconds from the first call at 10s,
samples screenshots once per second, and supplies the latest 10 screenshots and
preceding 10 seconds of execution history. Pending inference continues to skip
scheduled submissions. Tests pass; no gameplay run was made and score impact is
unvalidated. See `docs/archive/experiments/GCA-Starter-V2.0.17-strategic-frequency.md`.
V2.0.18 removes post-mortem and script-consolidation status lines from the
captured CLI output; report generation is unchanged. Targeted tests pass and no
gameplay benchmark was run. See
`docs/archive/experiments/GCA-Starter-V2.0.18-quiet-sysout.md`.
V2.0.19 shortens generated local and ABTI run folder names to the compact
version-timestamp-agent form, such as `v2019-20261220_123456-gcastarter`.
Gameplay behavior is unchanged. Focused tests pass; no gameplay benchmark was
run. See `docs/archive/experiments/GCA-Starter-V2.0.19-compact-run-folders.md`.
V2.0.20 loads compatible standard and lifecycle scripts from
`agents/_gcastarter/script_library.json` at episode initialization and prioritizes
the last successful restart script. Targeted tests pass; no gameplay benchmark was
run. See `docs/archive/experiments/GCA-Starter-V2.0.20-standard-script-library.md`.
V2.0.21 adds `--fasteval5`: five fast-eval repetitions with an average raw and
normalized score for each game and an average normalized score across the fast-eval
games. No gameplay run was started. See
`docs/archive/experiments/GCA-Starter-V2.0.21-fasteval5.md`.
V2.0.22 replaces permanent title-screen blocking after a failed 10-second
lifecycle recovery with a two-second retry cooldown. The matched five-run,
100-second fast evaluation (GPT-6-Luna medium, prompt v2, seed 67) averaged
0.056867 normalized across Asteroid Capitalist (0.084028) and Off Line (0.029706),
compared with V2.0.21's 0.057262 (0.080208 and 0.034315). The overall score did not
improve; Off Line's restart screen remained visible for long periods. Nine of ten
visual post-mortems completed, and script consolidation recommended no additions.
See `docs/archive/experiments/GCA-Starter-V2.0.22-lifecycle-retry.md`.
V2.0.23 fixes the official runner's top-level aggregate for repeated runs. The
V2.0.22 CLI had reported correct five-run averages, but `results.json` and
`results.md` showed the final repetition's aggregate. Future multi-run artifacts
now average the run-level aggregates. The regression and 101 affected tests pass;
no gameplay rerun was needed because this change affects reporting only. See
`docs/archive/experiments/GCA-Starter-V2.0.23-run-aggregate.md`.
V2.0.24 updates the current `--qwen4` model ID to
`qwen4-35b-a3b-compact`. The earlier V2.0.15 model ID remains in its historical
record; no gameplay or live endpoint preflight was run for this correction. See
`docs/archive/experiments/GCA-Starter-V2.0.24-qwen4-compact.md`.
V2.0.25 adds the median (`P50`) successful model response latency beside P95 in
standard and five-run CLI evaluation output. Missing latency samples are reported
as `N/A`; no gameplay benchmark was run for this reporting-only change. See
`docs/archive/experiments/GCA-Starter-V2.0.25-response-p50.md`.
V2.0.26 adds concise descriptions derived from validated timed steps to all 150
standard scripts and to subsequently registered LLM scripts. The strategic prompt
receives only script IDs and descriptions; the LLM's existing script response
schema remains `script_id` plus `steps`. No gameplay benchmark was run for this
catalogue change. See
`docs/archive/experiments/GCA-Starter-V2.0.26-script-descriptions.md`.
V2.0.27 sends `reasoning_effort: low` on the `--qwen4` Strata request. The
Qwen3.8 and Codex app-server paths retain their previous reasoning settings. The
request trace records the effective value. Focused tests pass; no gameplay run
was performed. See
`docs/archive/experiments/GCA-Starter-V2.0.27-qwen4-low-reasoning.md`.
The V2.0.10 Off Line post-mortem's reported 31-second restart interval was not
continuous: retained screenshots show multiple short active rounds separated by
title/death frames. The earlier interval estimate was too coarse.

The previous GCA Starter profile `V1.2.13-GCA-Starter` includes runtime
selection of gameplay prompts A–G, with D as default, gates NotebookExplorer
reward updates on a confirmed preceding CPU explorer action, and defaults
`--fasteval` to 100 seconds per game. Explicit duration overrides and the
standard 300-second profile are unchanged. Its standard benchmark result was not
validated; the historical result rows below are unchanged.

V10.3.1 is the current registered global profile after candidate-identity and
custom-profile corrections. Its gameplay score remains unvalidated until a standard
four-game run is completed; no result row is recorded yet.

This table is the cumulative comparison record for the official four-game GGA
practice suite. Scores are `raw / normalized`; normalized scores use the public GGA
reference/floor and official unweighted mean. An unscored game contributes zero to
the aggregate, while scoring coverage reports how many games have a trusted raw
score. The comparable aggregate averages only games with finite evaluator raw and
normalized scores; historical rows with complete four-game coverage therefore match
the official aggregate. Latencies are seconds except screenshot capture, which is milliseconds;
latency cells are `mean / p95`. Actions/s counts successfully completed high-level
action commands per episode second. Errors/timeouts counts execution errors and
90-second decision deadline expirations; duration-budget completion is expected.

## Historical 600-second results

| Version | Agent / model configuration | Asteroid Capitalist (raw / norm) | Blarglike (raw / norm) | Cavebots (raw / norm) | Off Line (raw / norm) | Official aggregate normalized | Comparable aggregate (scored games) | Scoring coverage | Screenshot latency mean/p95 (ms) | Decision latency mean/p95 (s) | Observation-to-action mean/p95 (s) | Actions/s | Model calls | Total tokens | Errors/timeouts |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| V1 | GPT-6-Luna / medium (Cavebots scoring backfill) | 300 / 0.052083 | 5 / 0.004440 | 132 / 0.220000 | 46 / 0.058899 | 0.083855 | 0.083855 | 4/4 | 64.639 / N/A | 9.339 / 14.489 | N/A / N/A | N/A | 305 | 15555280 | 0 errors / 0 timeouts; Cavebots from supplemental 600 s rerun |
| V1.1 | gpt-6-luna / medium | 590.000 / 0.102431 | 4.000 / 0.003330 | 121.000 / 0.201667 | 53.000 / 0.067862 | 0.093822 | 0.093822 | 4/4 | 64.839 / 126.996 | 9.470 / 15.643 | 9.560 / 15.800 | 0.0938 | 247 | 12277385 | 0 errors / 0 timeouts |
| V2 | CPU-only adaptive explorer | 0.000 / 0.000000 | 1.000 / 0.000000 | 0.000 / 0.000000 | 18.000 / 0.023047 | 0.005762 | 0.005762 | 4/4 | 56.268 / 82.013 | 0.015 / 0.021 | 0.201 / 0.217 | 4.7542 | 0 | 0 | 0 errors / 0 timeouts |
| V2-corrected | CPU-only adaptive explorer | 0.000 / 0.000000 | 2.000 / 0.001110 | 141.000 / 0.235000 | 43.000 / 0.055058 | 0.072792 | 0.072792 | 4/4 | 60.723 / 108.027 | 0.015 / 0.022 | 0.200 / 0.216 | 3.5213 | 0 | 0 | 0 errors / 0 timeouts |
| V2-final | CPU-only adaptive explorer | 420.000 / 0.072917 | 1.000 / 0.000000 | 223.000 / 0.371667 | 45.000 / 0.057618 | 0.125550 | 0.125550 | 4/4 | 71.334 / 124.769 | 0.016 / 0.024 | 0.200 / 0.216 | 3.1612 | 0 | 0 | 0 errors / 0 timeouts |
| V3 | hybrid CPU explorer + gpt-6-luna / medium | 570.000 / 0.098958 | 1.000 / 0.000000 | 320.000 / 0.533333 | 58.000 / 0.074264 | 0.176639 | 0.176639 | 4/4 | 73.359 / 125.344 | 0.016 / 0.024 | 0.200 / 0.212 | 1.2896 | 189 | 8222044 | 0 errors / 0 timeouts |
| V4 | hybrid CPU explorer + gpt-6-luna / medium | 900.000 / 0.156250 | 1.000 / 0.000000 | 142.000 / 0.236667 | 47.000 / 0.060179 | 0.113274 | 0.113274 | 4/4 | 64.099 / 121.914 | 0.015 / 0.023 | 0.200 / 0.214 | 0.7996 | 207 | 8736157 | 0 errors / 0 timeouts |
| V4.1 | hybrid CPU explorer + gpt-6-luna / medium | 220.000 / 0.038194 | 2.000 / 0.001110 | 362.000 / 0.603333 | 16.000 / 0.020487 | 0.165781 | 0.165781 | 4/4 | 72.164 / 123.400 | 0.016 / 0.023 | 0.201 / 0.213 | 4.2292 | 163 | 6420106 | 0 errors / 0 timeouts |
| V5 | hybrid CPU explorer + gpt-6-luna / medium | 340.000 / 0.059028 | 2.000 / 0.001110 | 175.000 / 0.291667 | 19.000 / 0.024328 | 0.094033 | 0.094033 | 4/4 | 68.954 / 120.447 | 0.031 / 0.043 | 0.200 / 0.213 | 4.2142 | 248 | 4673615 | 0 errors / 0 timeouts |
| V5.1 | hybrid CPU explorer + gpt-6-luna / medium | 760.000 / 0.131944 | 2.000 / 0.001110 | 216.000 / 0.360000 | 12.000 / 0.015365 | 0.127105 | 0.127105 | 4/4 | 71.727 / 127.551 | 0.031 / 0.044 | 0.201 / 0.206 | 3.3058 | 212 | 7041319 | 0 errors / 0 timeouts |
| V6 | hybrid CPU explorer + gpt-6-luna / medium | 520.000 / 0.090278 | 3.000 / 0.002220 | 245.000 / 0.408333 | 16.000 / 0.020487 | 0.130329 | 0.130329 | 4/4 | 69.471 / 122.644 | 0.032 / 0.047 | 0.201 / 0.211 | 4.1546 | 148 | 4978964 | 0 errors / 0 timeouts |
| V6.3-4B-Native | hybrid CPU explorer + game2player-4b / off | 210.000 / 0.036458 | 4.000 / 0.003330 | 222.000 / 0.370000 | 13.000 / 0.016645 | 0.106608 | 0.106608 | 4/4 | 70.995 / 121.489 | 0.032 / 0.045 | 0.200 / 0.214 | 4.1513 | 309 | 6711455 | 0 execution errors / 0 timeouts |
| V6.4-Strata | hybrid CPU explorer + strata-qwen3.8-flash-next-iq3_s / medium | 150.000 / 0.026042 | 6.000 / 0.005549 | 197.000 / 0.328333 | 21.000 / 0.026889 | 0.096703 | 0.096703 | 4/4 | 111.532 / 237.238 | 0.040 / 0.069 | 0.280 / 0.411 | 3.2875 | 73 | 1723995 | 0 errors / 0 timeouts |
| V6.4-4B-Native-64K | hybrid CPU explorer + game2player-4b / off | 230.000 / 0.039931 | 4.000 / 0.003330 | 273.000 / 0.455000 | 17.000 / 0.021767 | 0.130007 | 0.130007 | 4/4 | 70.673 / 122.943 | 0.032 / 0.045 | 0.201 / 0.213 | 4.0912 | 1232 | 13606592 | 0 errors / 0 timeouts |
| V6.4-4B-Structured-64K | hybrid CPU explorer + game2player-4b / off | 500.000 / 0.086806 | 1.000 / 0.000000 | 134.000 / 0.223333 | 82.000 / 0.104994 | 0.103783 | 0.103783 | 4/4 | 80.785 / 144.693 | 0.034 / 0.049 | 0.214 / 0.396 | 2.3183 | 558 | 14590223 | 0 errors / 0 timeouts |
| V6.6 | CPU-only adaptive explorer | 270.000 / 0.046875 | 4.000 / 0.003330 | 275.000 / 0.458333 | 0.000 / 0.000000 | 0.127134 | 0.127134 | 4/4 | 85.883 / 146.528 | 0.018 / 0.027 | 0.203 / 0.224 | 4.1913 | 0 | 0 | 0 errors / 0 timeouts |
| V7-pre-correction | hybrid CPU explorer + game2player-4b / off | 310.000 / 0.053819 | 1.000 / 0.000000 | 204.000 / 0.340000 | 0.000 / 0.000000 | 0.098455 | 0.098455 | 4/4 | 68.617 / 123.771 | 0.031 / 0.044 | 0.201 / 0.209 | 2.8129 | 200 | 7538735 | 0 errors / 0 timeouts |
| V7 | hybrid CPU explorer + game2player-4b / off | 210.000 / 0.036458 | 2.000 / 0.001110 | 192.000 / 0.320000 | 0.000 / 0.000000 | 0.089392 | 0.089392 | 4/4 | 70.077 / 127.494 | 0.031 / 0.045 | 0.201 / 0.208 | 2.5525 | 221 | 5324252 | 0 errors / 0 timeouts |
| V7-GPT6-Luna-Medium | hybrid CPU explorer + gpt-6-luna / medium | 530.000 / 0.092014 | 9.000 / 0.008879 | 212.000 / 0.353333 | 0.000 / 0.000000 | 0.113557 | 0.113557 | 4/4 | 70.156 / 128.449 | 0.031 / 0.044 | 0.201 / 0.202 | 3.2342 | 220 | 7247332 | 0 errors / 0 timeouts |
| V2.0.14-GCA-Starter | notebook generic explorer + gpt-6-luna | 540.000 / 0.093750 | 0.000 / 0.000000 | 127.000 / 0.211667 | 12.000 / 0.015365 | 0.080195 | 0.080195 | 4/4 | 57.328 / 80.800 | 0.021 / 0.034 | 0.079 / 0.112 | 1.7879 | 73 | N/A | 0 errors / 1 timeouts |
| V2.0.14-GCA-Starter (run gcastarter-20261219_221127) | notebook generic explorer + gpt-6-luna | 700.000 / 0.121528 | 0.000 / 0.000000 | 90.000 / 0.150000 | 12.000 / 0.015365 | 0.071723 | 0.071723 | 4/4 | 56.442 / 79.300 | 0.021 / 0.036 | 0.077 / 0.113 | 1.6829 | 71 | N/A | 0 errors / 1 timeouts |

V1's Cavebots score and four-game aggregate include a supplemental 600-second rerun
using the V1 model, reasoning effort and seed; its original full-suite Cavebots episode
had no usable score. V1 calls and tokens include both the original suite and this
supplemental episode. V1 latency fields remain from the original full-suite run because
its historical latency summary was not recomputed with the supplemental samples.

An earlier V1.1 attempt was stopped during Blarglike at the user's request. The later
completed V1.1 run is the comparison row above; both runs' artifacts and chronology are
documented in `docs/archive/experiments/V1.1.md`.

## 300-second results

ABTI protocol: four official games, 300 seconds per game, seed 67, one run, headless.
The same official score normalization and metric definitions apply. The first baseline
is the current V7 configuration, labelled `V7-300s`; it does not replace V7's
historical 600-second record.

The first `V7.1` row below is configuration-invalid for V7.1 comparisons: run
`20261201_1331` used the strategic response mode without the V7.1 profile. The
completed V7.1 reference used for V8.0 is run `20261201_1610`, aggregate 0.128870;
its per-game results are recorded in `docs/archive/experiments/V8.0.md`.

| Version | Agent / model configuration | Asteroid Capitalist (raw / norm) | Blarglike (raw / norm) | Cavebots (raw / norm) | Off Line (raw / norm) | Official aggregate normalized | Comparable aggregate (scored games) | Scoring coverage | Screenshot latency mean/p95 (ms) | Decision latency mean/p95 (s) | Observation-to-action mean/p95 (s) | Actions/s | Model calls | Total tokens | Errors/timeouts |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| V7-300s | hybrid CPU explorer + gpt-6-luna / medium | 560.000 / 0.097222 | 2.000 / 0.001110 | 130.000 / 0.216667 | 0.000 / 0.000000 | 0.078750 | 0.078750 | 4/4 | 73.651 / 140.683 | 0.031 / 0.046 | 0.206 / 0.216 | 3.6350 | 110 | 3419444 | 0 errors / 0 timeouts |
| V7.1 | hybrid CPU explorer + gpt-6-luna / medium | 860.000 / 0.149306 | 1.000 / 0.000000 | 196.000 / 0.326667 | 0.000 / 0.000000 | 0.118993 | 0.118993 | 4/4 | 75.247 / 126.619 | 0.031 / 0.043 | 0.201 / 0.205 | 3.1633 | 98 | 6370268 | 0 errors / 0 timeouts |
| V7.1 (run 20261201_1632) | hybrid CPU explorer + gpt-6-luna / medium | 210.000 / 0.036458 | 2.000 / 0.001110 | 122.000 / 0.203333 | 11.000 / 0.014085 | 0.063747 | 0.063747 | 4/4 | 65.573 / 116.590 | 0.030 / 0.043 | 0.201 / 0.207 | 2.7283 | 109 | 3702050 | 0 errors / 0 timeouts |
| V8.0 | hybrid CPU explorer + gpt-6-luna / medium | 320.000 / 0.055556 | 3.000 / 0.002220 | 154.000 / 0.256667 | 7.000 / 0.008963 | 0.080851 | 0.080851 | 4/4 | 68.108 / 119.503 | 0.031 / 0.043 | 0.201 / 0.211 | 3.7525 | 63 | 2104687 | 0 errors / 0 timeouts |
| V8.0 (run 20261201_1814) | hybrid CPU explorer + gpt-6-luna / medium | 640.000 / 0.111111 | 3.000 / 0.002220 | 286.000 / 0.476667 | 8.000 / 0.010243 | 0.150060 | 0.150060 | 4/4 | 68.348 / 121.876 | 0.031 / 0.043 | 0.201 / 0.211 | 3.6708 | 62 | 1989484 | 0 errors / 0 timeouts |
| V8.0-corrected | hybrid CPU explorer + gpt-6-luna / medium | 540.000 / 0.093750 | 3.000 / 0.002220 | 260.000 / 0.433333 | 9.000 / 0.011524 | 0.135207 | 0.135207 | 4/4 | 68.834 / 117.772 | 0.031 / 0.043 | 0.201 / 0.213 | 3.8433 | 57 | 1966703 | 0 errors / 0 timeouts |
| V8.0-corrected (run 20261201_1927) | hybrid CPU explorer + gpt-6-luna / medium | 640.000 / 0.111111 | 4.000 / 0.003330 | 223.000 / 0.371667 | 10.000 / 0.012804 | 0.124728 | 0.124728 | 4/4 | 68.774 / 121.518 | 0.031 / 0.043 | 0.201 / 0.210 | 3.7367 | 57 | 1950523 | 0 errors / 0 timeouts |
| V8.1 | hybrid CPU explorer + gpt-6-luna / medium | 0.000 / 0.000000 | 1.000 / 0.000000 | 97.000 / 0.161667 | 46.000 / 0.058899 | 0.055141 | 0.055141 | 4/4 | 66.972 / 124.933 | 0.045 / 0.066 | 0.257 / 0.484 | 0.0042 | 54 | 1585432 | 0 errors / 0 timeouts |
| V8.1 (run 20261201_2155) | hybrid CPU explorer + gpt-6-luna / medium | 300.000 / 0.052083 | 6.000 / 0.005549 | 165.000 / 0.275000 | 10.000 / 0.012804 | 0.086359 | 0.086359 | 4/4 | 68.361 / 117.901 | 0.046 / 0.066 | 0.202 / 0.215 | 3.3983 | 49 | 1108234 | 0 errors / 0 timeouts |
| V8.1b | hybrid CPU explorer + gpt-6-luna / medium | 440.000 / 0.076389 | 2.000 / 0.001110 | 296.000 / 0.493333 | 82.000 / 0.104994 | 0.168956 | 0.168956 | 4/4 | 68.146 / 116.972 | 0.046 / 0.066 | 0.203 / 0.212 | 3.2742 | 120 | 1478255 | 0 errors / 0 timeouts |
| V8.1c | hybrid CPU explorer + gpt-6-luna / medium | 630.000 / 0.109375 | 4.000 / 0.003330 | 147.000 / 0.245000 | 33.000 / 0.042254 | 0.099990 | 0.099990 | 4/4 | 67.504 / 113.437 | 0.046 / 0.067 | 0.202 / 0.211 | 3.5475 | 117 | 1362478 | 0 errors / 0 timeouts |
| V8.1b-control | hybrid CPU explorer + gpt-6-luna / medium | 340.000 / 0.059028 | 2.000 / 0.001110 | 189.000 / 0.315000 | 31.000 / 0.039693 | 0.103708 | 0.103708 | 4/4 | 68.507 / 118.150 | 0.046 / 0.067 | 0.204 / 0.214 | 3.2467 | 121 | 1560281 | 0 errors / 0 timeouts |
| V8.1d | hybrid CPU explorer + gpt-6-luna / medium | 440.000 / 0.076389 | 4.000 / 0.003330 | 211.000 / 0.351667 | 71.000 / 0.090909 | 0.130574 | 0.130574 | 4/4 | 66.066 / 117.557 | 0.045 / 0.067 | 0.204 / 0.216 | 3.3958 | 121 | 1294650 | 0 errors / 0 timeouts |
| V8.1e | hybrid CPU explorer + gpt-6-luna / low | 340.000 / 0.059028 | 6.000 / 0.005549 | 156.000 / 0.260000 | 40.000 / 0.051216 | 0.093948 | 0.093948 | 4/4 | 69.590 / 122.762 | 0.046 / 0.067 | 0.203 / 0.211 | 3.1383 | 121 | 1558988 | 0 errors / 0 timeouts |
| V8.1f | hybrid CPU explorer + gpt-6-luna / medium | 240.000 / 0.041667 | 3.000 / 0.002220 | 185.000 / 0.308333 | 25.000 / 0.032010 | 0.096057 | 0.096057 | 4/4 | 69.105 / 119.430 | 0.046 / 0.067 | 0.204 / 0.216 | 3.2817 | 121 | 1565231 | 0 errors / 0 timeouts |
| V8.1b-control-run2 | hybrid CPU explorer + gpt-6-luna / medium | 490.000 / 0.085069 | 3.000 / 0.002220 | 274.000 / 0.456667 | 25.000 / 0.032010 | 0.143992 | 0.143992 | 4/4 | 67.702 / 115.370 | 0.046 / 0.067 | 0.203 / 0.214 | 3.1975 | 121 | 1481369 | 0 errors / 0 timeouts |
| V8.1f-run2 | hybrid CPU explorer + gpt-6-luna / medium | 260.000 / 0.045139 | 2.000 / 0.001110 | 235.000 / 0.391667 | 25.000 / 0.032010 | 0.117481 | 0.117481 | 4/4 | 73.702 / 124.860 | 0.046 / 0.067 | 0.205 / 0.216 | 3.3742 | 120 | 1551692 | 0 errors / 0 timeouts |
| V8.1d-run2 | hybrid CPU explorer + gpt-6-luna / medium | 160.000 / 0.027778 | 1.000 / 0.000000 | 152.000 / 0.253333 | 25.000 / 0.032010 | 0.078280 | 0.078280 | 4/4 | 68.733 / 118.259 | 0.047 / 0.069 | 0.203 / 0.217 | 3.2258 | 109 | 1287986 | 0 errors / 0 timeouts |
| V8.3 | hybrid CPU explorer + gpt-6-luna / medium | 210.000 / 0.036458 | 1.000 / 0.000000 | 272.000 / 0.453333 | 25.000 / 0.032010 | 0.130450 | 0.130450 | 4/4 | 124.996 / 264.381 | 0.047 / 0.071 | 0.441 / 0.738 | 2.9133 | 105 | 1295322 | 0 errors / 0 timeouts |
| V8.4 | hybrid CPU explorer + gpt-6-luna / medium | 140.000 / 0.024306 | 3.000 / 0.002220 | 290.000 / 0.483333 | 25.000 / 0.032010 | 0.135467 | 0.135467 | 4/4 | 115.195 / 265.649 | 0.050 / 0.073 | 0.431 / 0.742 | 2.8600 | 98 | 1230693 | 0 errors / 0 timeouts |
| V8.8.3 | hybrid CPU explorer + gpt-6-luna / medium | 130.000 / 0.022569 | 1.000 / 0.000000 | 263.000 / 0.438333 | 38.000 / 0.048656 | 0.127390 | 0.127390 | 4/4 | 55.538 / 105.471 | 0.011 / 0.013 | 0.267 / 0.321 | 4.0317 | 89 | 1283904 | 0 errors / 0 timeouts |
| V8.8.4 | hybrid CPU explorer + gpt-6-luna / medium | 140.000 / 0.024306 | 1.000 / 0.000000 | 135.000 / 0.225000 | 27.000 / 0.034571 | 0.070969 | 0.070969 | 4/4 | 54.523 / 103.392 | 0.009 / 0.012 | 0.265 / 0.316 | 4.0283 | 95 | 1362696 | 0 errors / 0 timeouts |
| V8.8.5 | hybrid CPU explorer + gpt-6-luna / medium | 190.000 / 0.032986 | 2.000 / 0.001110 | 92.000 / 0.153333 | 53.000 / 0.067862 | 0.063823 | 0.063823 | 4/4 | 53.850 / 101.410 | 0.012 / 0.014 | 0.267 / 0.316 | 4.0333 | 93 | 1411346 | 0 errors / 0 timeouts |
| V8.8.6 | hybrid CPU explorer + gpt-6-luna / medium | 180.000 / 0.031250 | 1.000 / 0.000000 | 120.000 / 0.200000 | 25.000 / 0.032010 | 0.065815 | 0.065815 | 4/4 | 56.303 / 101.958 | 0.007 / 0.013 | 0.270 / 0.318 | 2.6017 | 97 | 1235904 | 0 errors / 0 timeouts |
| V8.8.7 | hybrid CPU explorer + gpt-6-luna / medium | 230.000 / 0.039931 | 1.000 / 0.000000 | 129.000 / 0.215000 | 82.000 / 0.104994 | 0.089981 | 0.089981 | 4/4 | 55.607 / 97.383 | 0.007 / 0.012 | 0.268 / 0.308 | 2.6683 | 87 | 1301666 | 0 errors / 0 timeouts |
| V8.8.8-A | hybrid CPU explorer + gpt-6-luna / medium | 0.000 / 0.000000 | 1.000 / 0.000000 | 110.000 / 0.183333 | 25.000 / 0.032010 | 0.053836 | 0.053836 | 4/4 | 56.489 / 103.256 | 0.008 / 0.014 | 0.263 / 0.356 | 0.0133 | 100 | 1547454 | 0 errors / 0 timeouts |
| V8.8.8-B | hybrid CPU explorer + gpt-6-luna / medium | 0.000 / 0.000000 | 1.000 / 0.000000 | 107.000 / 0.178333 | 25.000 / 0.032010 | 0.052586 | 0.052586 | 4/4 | 52.784 / 106.146 | 0.009 / 0.016 | 0.257 / 0.312 | 0.0200 | 103 | 1606129 | 0 errors / 0 timeouts |
| V8.8.8-C | hybrid CPU explorer + gpt-6-luna / medium | 130.000 / 0.022569 | 2.000 / 0.001110 | 49.000 / 0.081667 | 25.000 / 0.032010 | 0.034339 | 0.034339 | 4/4 | 57.221 / 104.366 | 0.009 / 0.015 | 0.265 / 0.325 | 0.0233 | 106 | 1678497 | 46 errors / 0 timeouts |
| V8.8.9-E01 | hybrid CPU explorer + gpt-6-luna / medium | 610.000 / 0.105903 | 1.000 / 0.000000 | 0.000 / 0.000000 | 33.000 / 0.042254 | 0.037039 | 0.037039 | 4/4 | 131.769 / 230.787 | 0.008 / 0.015 | 0.226 / 0.400 | 3.1858 | 0 | 0 | 0 errors / 0 timeouts |
| V8.8.9-E02 | hybrid CPU explorer + gpt-6-luna / medium | 140.000 / 0.024306 | 1.000 / 0.000000 | 122.000 / 0.203333 | 25.000 / 0.032010 | 0.064912 | 0.064912 | 4/4 | 56.280 / 106.220 | 0.007 / 0.014 | 0.264 / 0.315 | 1.5667 | 0 | 0 | 0 errors / 0 timeouts |
| V8.8.9-E03 | hybrid CPU explorer + gpt-6-luna / medium | 130.000 / 0.022569 | 1.000 / 0.000000 | 122.000 / 0.203333 | 43.000 / 0.055058 | 0.070240 | 0.070240 | 4/4 | 53.606 / 104.267 | 0.008 / 0.018 | 0.264 / 0.314 | 1.6558 | 116 | 1903073 | 0 errors / 0 timeouts |
| V8.8.9-E04 | hybrid CPU explorer + gpt-6-luna / medium | 90.000 / 0.015625 | 1.000 / 0.000000 | 132.000 / 0.220000 | 25.000 / 0.032010 | 0.066909 | 0.066909 | 4/4 | 56.810 / 106.581 | 0.008 / 0.018 | 0.265 / 0.315 | 1.6617 | 114 | 1898639 | 0 errors / 0 timeouts |
| V8.8.9-E05 | hybrid CPU explorer + gpt-6-luna / medium | 170.000 / 0.029514 | 1.000 / 0.000000 | 128.000 / 0.213333 | 27.000 / 0.034571 | 0.069355 | 0.069355 | 4/4 | 57.566 / 104.592 | 0.008 / 0.017 | 0.265 / 0.313 | 1.7192 | 117 | 1890544 | 0 errors / 0 timeouts |
| V8.8.9-E06 | hybrid CPU explorer + gpt-6-luna / medium | 180.000 / 0.031250 | 1.000 / 0.000000 | 122.000 / 0.203333 | 36.000 / 0.046095 | 0.070170 | 0.070170 | 4/4 | 53.025 / 106.679 | 0.007 / 0.017 | 0.262 / 0.315 | 1.6383 | 118 | 1904626 | 0 errors / 0 timeouts |
| V8.8.9 | hybrid CPU explorer + gpt-6-luna / medium | 110.000 / 0.019097 | 2.000 / 0.001110 | 112.000 / 0.186667 | 53.000 / 0.067862 | 0.068684 | 0.068684 | 4/4 | 43.355 / 80.625 | 0.010 / 0.020 | 0.256 / 0.297 | 1.7600 | 101 | 1433309 | 0 errors / 0 timeouts |
| V8.8.9 (run ablation_02) | hybrid CPU explorer + gpt-6-luna / medium | 140.000 / 0.024306 | 3.000 / 0.002220 | 132.000 / 0.220000 | 82.000 / 0.104994 | 0.087880 | 0.087880 | 4/4 | 40.417 / 80.718 | 0.010 / 0.018 | 0.251 / 0.295 | 1.8025 | 103 | 1555300 | 0 errors / 0 timeouts |
| V9 | hybrid CPU explorer + gpt-6-luna / medium | N/A / 0.000000 | N/A / 0.000000 | N/A / 0.000000 | N/A / 0.000000 | 0.000000 | N/A | 0/4 | 61.955 / 91.700 | 0.035 / 0.057 | 0.097 / 0.145 | 4.8550 | 106 | 1684697 | 0 errors / 1 timeouts; 4 unscored |
| V9 (run 20261206_1454) | hybrid CPU explorer + gpt-6-luna / medium | 10.000 / 0.001736 | 1.000 / 0.000000 | 107.000 / 0.178333 | 53.000 / 0.067862 | 0.061983 | 0.061983 | 4/4 | 57.069 / 81.000 | 0.029 / 0.040 | 0.086 / 0.117 | 4.8775 | 99 | 1548704 | 0 errors / 1 timeouts |
| V10 (config invalid; 20261206_1553) | hybrid CPU explorer + gpt-6-luna / medium | 0.000 / 0.000000 | 1.000 / 0.000000 | 90.000 / 0.150000 | 83.000 / 0.106274 | 0.064069 | 0.064069 | 4/4 | 57.255 / 81.500 | 0.029 / 0.041 | 0.087 / 0.118 | 4.8300 | 99 | 1633046 | 0 errors / 0 timeouts |
| V10 | hybrid CPU explorer + gpt-6-luna / medium | 10.000 / 0.001736 | 1.000 / 0.000000 | 90.000 / 0.150000 | 62.000 / 0.079385 | 0.057780 | 0.057780 | 4/4 | 57.260 / 81.300 | 0.035 / 0.049 | 0.093 / 0.124 | 4.8300 | 96 | 1818703 | 0 errors / 0 timeouts |
| V8.8.9 (run 20261206_2037) | hybrid CPU explorer + gpt-6-luna / medium | 490.000 / 0.085069 | 4.000 / 0.003330 | 121.000 / 0.201667 | 47.000 / 0.060179 | 0.087561 | 0.087561 | 4/4 | 88.879 / 156.500 | 0.061 / 0.096 | 0.150 / 0.237 | 4.2358 | 133 | 2245731 | 0 errors / 2 timeouts |
| V10.2 | hybrid CPU explorer + gpt-6-luna / medium | 280.000 / 0.048611 | 2.000 / 0.001110 | 124.000 / 0.206667 | 46.000 / 0.058899 | 0.078822 | 0.078822 | 4/4 | 85.119 / 158.800 | 0.078 / 0.126 | 0.163 / 0.269 | 3.7183 | 0 | 0 | 0 errors / 5 timeouts |
| V10.2 (run 20261206_2114) | hybrid CPU explorer + gpt-6-luna / medium | 0.000 / 0.000000 | 0.000 / 0.000000 | 90.000 / 0.150000 | 47.000 / 0.060179 | 0.052545 | 0.052545 | 4/4 | 59.754 / 92.400 | 0.134 / 0.179 | 0.193 / 0.267 | 1.3142 | 0 | 0 | 0 errors / 1549 timeouts |
| V10.2 (run 20261206_2309) | hybrid CPU explorer + gpt-6-luna / medium | 600.000 / 0.104167 | 1.000 / 0.000000 | 125.000 / 0.208333 | 47.000 / 0.060179 | 0.093170 | 0.093170 | 4/4 | 62.392 / 81.500 | 0.030 / 0.042 | 0.092 / 0.119 | 4.6148 | 121 | 3622553 | 0 errors / 0 timeouts |
| V10.2 (run 20261207_v102_submission_routing_300) | hybrid CPU explorer + gpt-6-luna / medium (submission routing) | 2950.000 / 0.512153 | 2666.000 / 1.000000 | 299.000 / 0.498333 | 776.000 / 0.993598 | 0.751021 | 0.751021 | 4/4 | 56.886 / 82.500 | 0.019 / 0.031 | 0.076 / 0.107 | 0.0767 | 0 | 0 | 0 errors / 0 timeouts |
| V10.2.71-lumine2 | Lumine2-EN / None | 100.000 / 0.017361 | 1.000 / 0.000000 | 299.000 / 0.498333 | 46.000 / 0.058899 | 0.143648 | 0.143648 | 4/4 | 55.008 / 69.600 | 0.135 / 0.202 | 0.190 / 0.269 | 0.1817 | 3277 | N/A | 0 errors / 489 timeouts |
| V10.2.72-lumine2-cpu | Lumine2-EN / None | 490.000 / 0.085069 | 1.000 / 0.000000 | 94.000 / 0.156667 | 56.000 / 0.071703 | 0.078360 | 0.078360 | 4/4 | 54.163 / 71.500 | 0.066 / 0.211 | 0.120 / 0.272 | 2.8500 | 1556 | N/A | 0 errors / 366 timeouts |
| V10.2.73-lumine2-force15 | Lumine2-EN / None | 0.000 / 0.000000 | 1.000 / 0.000000 | 299.000 / 0.498333 | 58.000 / 0.074264 | 0.143149 | 0.143149 | 4/4 | 56.472 / 70.900 | 0.137 / 0.202 | 0.193 / 0.270 | 0.1792 | 3167 | N/A | 0 errors / 429 timeouts |
| V10.2.74-lumine2-cpu-force15 | Lumine2-EN / None | 670.000 / 0.116319 | 2.000 / 0.001110 | 120.000 / 0.200000 | 57.000 / 0.072983 | 0.097603 | 0.097603 | 4/4 | 54.800 / 72.000 | 0.065 / 0.211 | 0.120 / 0.271 | 2.9908 | 1566 | N/A | 0 errors / 380 timeouts |
| V10.2.74-lumine2-cpu-force15 (run lumine2-cpu_four_games_300_seed67_force15_matched_02) | Lumine2-EN / None | 430.000 / 0.074653 | 2.000 / 0.001110 | 100.000 / 0.166667 | 57.000 / 0.072983 | 0.078853 | 0.078853 | 4/4 | 54.625 / 70.600 | 0.062 / 0.210 | 0.117 / 0.261 | 2.2817 | 1480 | N/A | 0 errors / 320 timeouts |
| V10.2.75-lumine2-cpu-arbitration | Lumine2-EN / None | 70.000 / 0.012153 | 1.000 / 0.000000 | 105.000 / 0.175000 | 49.000 / 0.062740 | 0.062473 | 0.062473 | 4/4 | 54.525 / 70.900 | 0.052 / 0.208 | 0.107 / 0.261 | 2.2183 | 1304 | N/A | 0 errors / 232 timeouts |
| V10.2.76-lumine2-cpu-verified-recovery | Lumine2-EN / None | 0.000 / 0.000000 | 1.000 / 0.000000 | 107.000 / 0.178333 | 46.000 / 0.058899 | 0.059308 | 0.059308 | 4/4 | 55.576 / 72.600 | 0.133 / 0.214 | 0.189 / 0.282 | 0.4075 | 2908 | N/A | 0 errors / 635 timeouts |
| V10.2.85-lumine2-cpu-async-execution | Lumine2-EN / None | 530.000 / 0.092014 | 1.000 / 0.000000 | 89.000 / 0.148333 | 46.000 / 0.058899 | 0.074812 | 0.074812 | 4/4 | 53.887 / 71.800 | 0.023 / 0.043 | 0.077 / 0.101 | 7.9617 | 976 | N/A | 0 errors / 20 timeouts |
| V10.2.92-lumine2-cpu-preserved-action-coverage | Lumine2 / None | 680.000 / 0.118056 | 1.000 / 0.000000 | 89.000 / 0.148333 | 30.000 / 0.038412 | 0.076200 | 0.076200 | 4/4 | 54.085 / 70.800 | 0.056 / 0.087 | 0.110 / 0.154 | 7.5375 | 602 | N/A | 0 errors / 3 timeouts |
| V10.2.94-lumine2-cpu-restartable-attempt-lifecycle | Lumine2 / None | 690.000 / 0.119792 | 4.000 / 0.003330 | 89.000 / 0.148333 | 24.000 / 0.030730 | 0.075546 | 0.075546 | 4/4 | 53.854 / 71.000 | 0.056 / 0.093 | 0.110 / 0.160 | 7.4992 | 632 | N/A | 0 errors / 12 timeouts |
| V10.2.95-lumine2-cpu-quoted-restart-prompts | Lumine2 / None | 690.000 / 0.119792 | 1.000 / 0.000000 | 89.000 / 0.148333 | 82.000 / 0.104994 | 0.093280 | 0.093280 | 4/4 | 54.058 / 71.600 | 0.062 / 0.121 | 0.116 / 0.183 | 7.3117 | 923 | N/A | 0 errors / 31 timeouts |
| V10.2.97-lumine2-cpu-busy-reset-recovery | Lumine2 / None | 710.000 / 0.123264 | 1.000 / 0.000000 | 89.000 / 0.148333 | 24.000 / 0.030730 | 0.075582 | 0.075582 | 4/4 | 54.628 / 71.700 | 0.062 / 0.120 | 0.117 / 0.186 | 4.6175 | 845 | N/A | 0 errors / 22 timeouts |
| V10.2.100-lumine2-cpu-frontier-arbitration | Lumine2 / None | 710.000 / 0.123264 | 1.000 / 0.000000 | 89.000 / 0.148333 | 24.000 / 0.030730 | 0.075582 | 0.075582 | 4/4 | 54.373 / 72.100 | 0.067 / 0.133 | 0.121 / 0.200 | 4.0958 | 872 | N/A | 0 errors / 70 timeouts |
| V10.2.104-lumine2-cpu-smart-quote-restart-dispatch | Lumine2-EN / None | 540.000 / 0.093750 | 4.000 / 0.003330 | 89.000 / 0.148333 | 24.000 / 0.030730 | 0.069036 | 0.069036 | 4/4 | 53.930 / 72.000 | 0.057 / 0.111 | 0.111 / 0.171 | 4.2475 | 635 | N/A | 0 errors / 30 timeouts |
| V10.2.96-gamescaling-direct-fresh-proposals | gamescaling / None | 0.000 / 0.000000 | 3.000 / 0.002220 | 89.000 / 0.148333 | 33.000 / 0.042254 | 0.048202 | 0.048202 | 4/4 | 57.198 / 80.700 | 0.016 / 0.025 | 0.074 / 0.103 | 3.4908 | 0 | 0 | 0 errors / 0 timeouts |
| V10.2.109-gcastarter-gamescaling | notebook generic explorer + gamescaling | 90.000 / 0.015625 | 2.000 / 0.001110 | 129.000 / 0.215000 | 42.000 / 0.053777 | 0.071378 | 0.071378 | 4/4 | 57.035 / 79.200 | 0.022 / 0.034 | 0.079 / 0.112 | 3.0692 | 3113 | N/A | 0 errors / 0 timeouts |
| V10.2.112-gcastarter-notebook-parity | notebook generic explorer + gamescaling | 20.000 / 0.003472 | 2.000 / 0.001110 | 135.000 / 0.225000 | 47.000 / 0.060179 | 0.072440 | 0.072440 | 4/4 | 57.800 / 78.500 | 0.019 / 0.029 | 0.076 / 0.106 | 1.4900 | 3228 | 23136187 | 0 errors / 1 timeouts |
| V10.2.114-ordered-collision-path | gamescaling / None | 0.000 / 0.000000 | 3.000 / 0.002220 | 89.000 / 0.148333 | 27.000 / 0.034571 | 0.046281 | 0.046281 | 4/4 | 57.539 / 82.000 | 0.060 / 0.099 | 0.118 / 0.178 | 3.8508 | 4888 | N/A | 0 errors / 0 timeouts |
| V10.2.115-gcastarter-model-select | notebook generic explorer + Qwen/Qwen3.5-0.8B | 360.000 / 0.062500 | 2.000 / 0.001110 | 235.000 / 0.391667 | 94.000 / 0.120359 | 0.143909 | 0.143909 | 4/4 | 56.543 / 78.600 | 0.017 / 0.029 | 0.074 / 0.105 | 1.4350 | 1717 | N/A | 0 errors / 2 timeouts |
| V10.2.118-gcastarter-codex-app-server | notebook generic explorer + Qwen/Qwen3.5-0.8B | 100.000 / 0.017361 | 2.000 / 0.001110 | 243.000 / 0.405000 | 77.000 / 0.098592 | 0.130516 | 0.130516 | 4/4 | 60.637 / 85.200 | 0.020 / 0.035 | 0.081 / 0.117 | 1.4483 | 1018 | N/A | 0 errors / 3 timeouts |
| V10.2.118-gcastarter-codex-app-server (run gcastarter-20261217T165643Z) | notebook generic explorer + gpt-6-luna | 460.000 / 0.079861 | 0.000 / 0.000000 | 236.000 / 0.393333 | 55.000 / 0.070423 | 0.135904 | 0.135904 | 4/4 | 59.124 / 88.700 | 0.019 / 0.031 | 0.078 / 0.118 | 1.0983 | 73 | N/A | 0 errors / 3 timeouts |
| V1.1.1-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 210.000 / 0.036458 | 2.000 / 0.001110 | 254.000 / 0.423333 | 53.000 / 0.067862 | 0.132191 | 0.132191 | 4/4 | 56.329 / 78.000 | 0.017 / 0.029 | 0.073 / 0.104 | 1.4317 | 1638 | N/A | 0 errors / 1 timeouts |
| V1.1.5-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 470.000 / 0.081597 | 2.000 / 0.001110 | 294.000 / 0.490000 | 46.000 / 0.058899 | 0.157901 | 0.157901 | 4/4 | 56.534 / 78.100 | 0.016 / 0.025 | 0.073 / 0.102 | 1.4758 | 1454 | N/A | 0 errors / 1 timeouts |
| V1.2.0-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 110.000 / 0.019097 | 1.000 / 0.000000 | 248.000 / 0.413333 | 52.000 / 0.066581 | 0.124753 | 0.124753 | 4/4 | 57.016 / 78.300 | 0.017 / 0.025 | 0.074 / 0.102 | 1.4892 | 1423 | N/A | 0 errors / 3 timeouts |
| V1.2.1-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 440.000 / 0.076389 | 2.000 / 0.001110 | 299.000 / 0.498333 | 38.000 / 0.048656 | 0.156122 | 0.156122 | 4/4 | 56.588 / 78.400 | 0.016 / 0.025 | 0.073 / 0.102 | 1.4617 | 1456 | 12357206 | 0 errors / 1 timeouts |
| V1.2.2-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 480.000 / 0.083333 | 1.000 / 0.000000 | 299.000 / 0.498333 | 94.000 / 0.120359 | 0.175506 | 0.175506 | 4/4 | 56.457 / 77.400 | 0.016 / 0.024 | 0.073 / 0.101 | 1.3350 | 1477 | 12485541 | 0 errors / 1 timeouts |
| V1.4.3-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 360.000 / 0.062500 | 2.000 / 0.001110 | 170.000 / 0.283333 | 47.000 / 0.060179 | 0.101781 | 0.101781 | 4/4 | 56.066 / 77.700 | 0.016 / 0.026 | 0.072 / 0.102 | 1.3250 | 3760 | N/A | 0 errors / 1 timeouts |
| V1.4.4-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 360.000 / 0.062500 | 2.000 / 0.001110 | 290.000 / 0.483333 | 60.000 / 0.076825 | 0.155942 | 0.155942 | 4/4 | 56.212 / 77.100 | 0.017 / 0.026 | 0.073 / 0.102 | 1.3500 | 3492 | N/A | 0 errors / 1 timeouts |
| V1.4.4-GCA-Starter (run gcastarter-20261218_062301) | notebook generic explorer + Qwen/Qwen3.5-0.8B | 0.000 / 0.000000 | 1.000 / 0.000000 | 107.000 / 0.178333 | 47.000 / 0.060179 | 0.059628 | 0.059628 | 4/4 | 56.281 / 76.900 | 0.019 / 0.030 | 0.075 / 0.106 | 0.5792 | 4715 | N/A | 0 errors / 1 timeouts |
| V1.2.3-GCA-Starter | notebook generic explorer + gamescaling | 390.000 / 0.067708 | 1.000 / 0.000000 | 290.000 / 0.483333 | 55.000 / 0.070423 | 0.155366 | 0.155366 | 4/4 | 56.204 / 76.700 | 0.016 / 0.025 | 0.072 / 0.100 | 1.5183 | 5992 | N/A | 0 errors / 2 timeouts |
| V1.2.3-GCA-Starter (run gcastarter-20261218_120741) | notebook generic explorer + gamescaling | 550.000 / 0.095486 | 1.000 / 0.000000 | 246.000 / 0.410000 | 94.000 / 0.120359 | 0.156461 | 0.156461 | 4/4 | 56.109 / 76.700 | 0.016 / 0.025 | 0.072 / 0.100 | 1.3292 | 5993 | N/A | 0 errors / 1 timeouts |
| V1.2.6-GCA-Starter | notebook generic explorer + gamescaling | 550.000 / 0.095486 | 1.000 / 0.000000 | 299.000 / 0.498333 | 94.000 / 0.120359 | 0.178544 | 0.178544 | 4/4 | 56.187 / 76.500 | 0.016 / 0.025 | 0.072 / 0.100 | 1.3175 | 5992 | N/A | 0 errors / 2 timeouts |
| V1.2.6-GCA-Starter (run gcastarter-20261219_065144) | notebook generic explorer + Qwen3.5-0.8B; gameplay G, Agent57 B (ABTI profile mismatch) | 820.000 / 0.142361 | 2.000 / 0.001110 | 95.000 / 0.158333 | 82.000 / 0.104994 | 0.101699 | 0.101699 | 4/4 | 58.380 / 78.600 | 0.015 / 0.025 | 0.073 / 0.102 | 1.6892 | 2470 | 19087399 | 0 errors / 1 timeouts |
| V1.2.7-GCA-Starter | notebook generic explorer + gamescaling | 550.000 / 0.095486 | 1.000 / 0.000000 | 246.000 / 0.410000 | 94.000 / 0.120359 | 0.156461 | 0.156461 | 4/4 | 56.147 / 77.000 | 0.016 / 0.025 | 0.072 / 0.100 | 1.3317 | 5994 | N/A | 0 errors / 0 timeouts |
| V1.2.8-GCA-Starter | notebook generic explorer + Qwen/Qwen3.5-0.8B | 720.000 / 0.125000 | 1.000 / 0.000000 | 299.000 / 0.498333 | 94.000 / 0.120359 | 0.185923 | 0.185923 | 4/4 | 56.587 / 78.300 | 0.016 / 0.025 | 0.073 / 0.102 | 1.3933 | 1131 | N/A | 0 errors / 1 timeouts |
| V1.2.8-GCA-Starter (run gcastarter-20261219_102746) | notebook generic explorer + Qwen/Qwen3.5-0.8B | 450.000 / 0.078125 | 2.000 / 0.001110 | 289.000 / 0.481667 | 107.000 / 0.137004 | 0.174476 | 0.174476 | 4/4 | 56.952 / 79.100 | 0.017 / 0.026 | 0.074 / 0.103 | 1.2283 | 1233 | N/A | 0 errors / 0 timeouts |
| V2.6.0-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 910.000 / 0.157986 | 0.000 / 0.000000 | 299.000 / 0.498333 | 106.000 / 0.135723 | 0.198011 | 0.198011 | 4/4 | 57.659 / 80.000 | 0.058 / 0.081 | 0.116 / 0.155 | 0.0000 | 116 | N/A | 0 errors / 89 timeouts |
| V2.7.3-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 650.000 / 0.112847 | 2.000 / 0.001110 | 115.000 / 0.191667 | 57.000 / 0.072983 | 0.094652 | 0.094652 | 4/4 | 56.109 / 80.300 | 0.051 / 0.082 | 0.107 / 0.161 | 0.0000 | 116 | N/A | 0 errors / 87 timeouts |
| V2.7.4-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 720.000 / 0.125000 | 3.000 / 0.002220 | 198.000 / 0.330000 | 57.000 / 0.072983 | 0.132551 | 0.132551 | 4/4 | 55.943 / 79.700 | 0.054 / 0.091 | 0.110 / 0.163 | 0.0000 | 116 | N/A | 0 errors / 87 timeouts |
| V2.7.7-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 740.000 / 0.128472 | 2.000 / 0.001110 | 144.000 / 0.240000 | 39.000 / 0.049936 | 0.104880 | 0.104880 | 4/4 | 61.227 / 90.900 | 0.071 / 0.107 | 0.132 / 0.190 | 2.3517 | 116 | N/A | 0 errors / 88 timeouts |
| V3.0.0-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 580.000 / 0.100694 | 1.000 / 0.000000 | 130.000 / 0.216667 | 82.000 / 0.104994 | 0.105589 | 0.105589 | 4/4 | 58.984 / 86.900 | 0.078 / 0.117 | 0.137 / 0.188 | 2.3967 | 116 | N/A | 0 errors / 87 timeouts |
| V3.1.2-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 690.000 / 0.119792 | 1.000 / 0.000000 | 123.000 / 0.205000 | 83.000 / 0.106274 | 0.107766 | 0.107766 | 4/4 | 61.984 / 87.800 | 0.086 / 0.150 | 0.148 / 0.207 | 2.1242 | 116 | N/A | 0 errors / 144 timeouts |
| V3.1.3-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 1270.000 / 0.220486 | 1.000 / 0.000000 | 121.000 / 0.201667 | 53.000 / 0.067862 | 0.122504 | 0.122504 | 4/4 | 61.464 / 88.100 | 0.090 / 0.151 | 0.151 / 0.207 | 2.1033 | 116 | N/A | 0 errors / 133 timeouts |
| V3.1.8-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 0.000 / 0.000000 | 2.000 / 0.001110 | 109.000 / 0.181667 | N/A / 0.000000 | 0.045694 | 0.060926 | 3/4 | 58.713 / 81.300 | 0.058 / 0.125 | 0.116 / 0.200 | 0.8100 | 38 | N/A | 0 errors / 37 timeouts; 1 unscored |
| V3.2.3-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 0.000 / 0.000000 | 2.000 / 0.001110 | 92.000 / 0.153333 | 9.000 / 0.011524 | 0.041492 | 0.041492 | 4/4 | 62.355 / 95.800 | 0.082 / 0.171 | 0.144 / 0.245 | 1.1117 | 39 | N/A | 0 errors / 1076 timeouts |
| V3.3.29-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 380.000 / 0.065972 | 1.000 / 0.000000 | 222.000 / 0.370000 | 82.000 / 0.104994 | 0.135241 | 0.135241 | 4/4 | 68.648 / 123.300 | 0.090 / 0.178 | 0.158 / 0.268 | 0.9242 | 163 | N/A | 0 errors / 1595 timeouts |
| V3.3.70-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 410.000 / 0.071181 | 1.333 / 0.000370 | 188.000 / 0.313333 | 31.000 / 0.039693 | 0.106144 | 0.106144 | 12/12 | 59.274 / 87.800 | 0.083 / 0.168 | 0.143 / 0.231 | 1.4878 | 400 | N/A | 0 errors / 2466 timeouts |
| V3.3.76-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 230.000 / 0.039931 | 1.000 / 0.000000 | 202.000 / 0.336667 | 14.000 / 0.017926 | 0.098631 | 0.098631 | 4/4 | 60.522 / 87.900 | 0.058 / 0.161 | 0.119 / 0.212 | 1.4658 | 69 | N/A | 0 errors / 477 timeouts |
| V3.3.105-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 190.000 / 0.032986 | 6.000 / 0.005549 | 111.000 / 0.185000 | 82.000 / 0.104994 | 0.082132 | 0.082132 | 4/4 | 60.105 / 88.800 | 0.049 / 0.165 | 0.109 / 0.217 | 0.6392 | 142 | N/A | 0 errors / 625 timeouts |
| V3.3.107-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 170.000 / 0.029514 | 2.000 / 0.001110 | 100.000 / 0.166667 | 46.000 / 0.058899 | 0.064047 | 0.064047 | 4/4 | 60.097 / 88.800 | 0.052 / 0.166 | 0.113 / 0.217 | 0.6975 | 125 | N/A | 0 errors / 745 timeouts |
| V3.3.107-GCA-Starter (run v33107-20261224_202458-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 110.000 / 0.019097 | 1.000 / 0.000000 | 99.000 / 0.165000 | 46.000 / 0.058899 | 0.060749 | 0.060749 | 4/4 | 60.659 / 90.600 | 0.056 / 0.167 | 0.117 / 0.219 | 0.6908 | 126 | N/A | 0 errors / 799 timeouts |
| V3.3.121-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 90.000 / 0.015625 | 2.000 / 0.001110 | 111.000 / 0.185000 | 46.000 / 0.058899 | 0.065158 | 0.065158 | 4/4 | 60.389 / 89.400 | 0.047 / 0.166 | 0.107 / 0.218 | 0.5417 | 123 | N/A | 0 errors / 732 timeouts |
| V3.3.124-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 130.000 / 0.022569 | 1.000 / 0.000000 | 130.000 / 0.216667 | 89.000 / 0.113956 | 0.088298 | 0.088298 | 4/4 | 60.929 / 91.400 | 0.052 / 0.167 | 0.113 / 0.220 | 0.6100 | 141 | N/A | 0 errors / 730 timeouts |
| V3.4.0-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 150.000 / 0.026042 | 4.000 / 0.003330 | 99.000 / 0.165000 | 61.000 / 0.078105 | 0.068119 | 0.068119 | 4/4 | 60.665 / 90.500 | 0.056 / 0.167 | 0.117 / 0.222 | 0.6558 | 148 | N/A | 0 errors / 790 timeouts |
| V3.4.0-GCA-Starter (run v340-20261225_104559-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 210.000 / 0.036458 | 2.000 / 0.001110 | 153.000 / 0.255000 | 87.000 / 0.111396 | 0.100991 | 0.100991 | 4/4 | 60.304 / 88.600 | 0.054 / 0.167 | 0.114 / 0.221 | 0.6417 | 146 | N/A | 0 errors / 794 timeouts |
| V3.4.2-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 120.000 / 0.020833 | 1.000 / 0.000000 | 220.000 / 0.366667 | 62.000 / 0.079385 | 0.116721 | 0.116721 | 4/4 | 62.054 / 98.700 | 0.053 / 0.165 | 0.115 / 0.229 | 0.6958 | 111 | N/A | 0 errors / 596 timeouts |
| V3.4.3-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 130.000 / 0.022569 | 1.000 / 0.000000 | 166.000 / 0.276667 | 86.000 / 0.110115 | 0.102338 | 0.102338 | 4/4 | 59.389 / 88.200 | 0.048 / 0.167 | 0.107 / 0.228 | 0.5933 | 108 | N/A | 0 errors / 666 timeouts |
| V3.4.3-GCA-Starter (run v343-20261225_164029-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 430.000 / 0.074653 | 1.000 / 0.000000 | 169.000 / 0.281667 | 82.000 / 0.104994 | 0.115328 | 0.115328 | 4/4 | 59.923 / 92.600 | 0.056 / 0.165 | 0.116 / 0.233 | 0.7200 | 124 | N/A | 0 errors / 571 timeouts |
| V3.4.4-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 180.000 / 0.031250 | 1.000 / 0.000000 | 145.000 / 0.241667 | 88.000 / 0.112676 | 0.096398 | 0.096398 | 4/4 | 60.496 / 91.100 | 0.057 / 0.163 | 0.118 / 0.226 | 0.7983 | 86 | N/A | 0 errors / 601 timeouts |
| V3.4.5-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 310.000 / 0.053819 | 2.000 / 0.001110 | 173.000 / 0.288333 | 62.000 / 0.079385 | 0.105662 | 0.105662 | 4/4 | 62.316 / 94.300 | 0.043 / 0.166 | 0.105 / 0.221 | 0.5075 | 129 | N/A | 0 errors / 581 timeouts |
| V3.4.6-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 0.000 / 0.000000 | 4.000 / 0.003330 | 135.000 / 0.225000 | 46.000 / 0.058899 | 0.071807 | 0.071807 | 4/4 | 60.461 / 90.700 | 0.067 / 0.166 | 0.127 / 0.225 | 0.6325 | 87 | N/A | 0 errors / 681 timeouts |
| V3.4.8-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 0.000 / 0.000000 | 1.000 / 0.000000 | 169.000 / 0.281667 | 46.000 / 0.058899 | 0.085141 | 0.085141 | 4/4 | 59.719 / 90.500 | 0.078 / 0.163 | 0.138 / 0.230 | 0.8317 | 70 | N/A | 0 errors / 662 timeouts |
| V3.4.12-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 130.000 / 0.022569 | 1.000 / 0.000000 | 158.000 / 0.263333 | 46.000 / 0.058899 | 0.086200 | 0.086200 | 4/4 | 59.162 / 88.100 | 0.061 / 0.163 | 0.121 / 0.225 | 0.8842 | 77 | N/A | 0 errors / 578 timeouts |
| V3.4.13-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 350.000 / 0.060764 | 1.000 / 0.000000 | 162.000 / 0.270000 | 46.000 / 0.058899 | 0.097416 | 0.097416 | 4/4 | 59.407 / 86.800 | 0.052 / 0.164 | 0.112 / 0.218 | 0.7100 | 75 | N/A | 0 errors / 593 timeouts |
| V3.4.13-GCA-Starter (run v3413-20261225_222304-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 150.000 / 0.026042 | 1.000 / 0.000000 | 234.000 / 0.390000 | 46.000 / 0.058899 | 0.118735 | 0.118735 | 4/4 | 59.613 / 88.600 | 0.053 / 0.166 | 0.113 / 0.220 | 0.7083 | 77 | N/A | 0 errors / 620 timeouts |
| V3.4.14-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 110.000 / 0.019097 | 2.000 / 0.001110 | 299.000 / 0.498333 | 46.000 / 0.058899 | 0.144360 | 0.144360 | 4/4 | 59.880 / 88.700 | 0.051 / 0.166 | 0.111 / 0.220 | 0.6650 | 75 | N/A | 0 errors / 619 timeouts |
| V3.4.15-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 160.000 / 0.027778 | 1.000 / 0.000000 | 142.000 / 0.236667 | 46.000 / 0.058899 | 0.080836 | 0.080836 | 4/4 | 59.727 / 88.200 | 0.053 / 0.165 | 0.112 / 0.218 | 0.7058 | 75 | N/A | 0 errors / 601 timeouts |
| V3.4.15-GCA-Starter (run v3415-20261225_235804-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 400.000 / 0.069444 | 1.000 / 0.000000 | 128.000 / 0.213333 | 46.000 / 0.058899 | 0.085419 | 0.085419 | 4/4 | 59.611 / 88.700 | 0.055 / 0.164 | 0.115 / 0.218 | 0.7058 | 75 | N/A | 0 errors / 646 timeouts |
| V3.4.15-GCA-Starter (run v3415-20261226_002344-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 190.000 / 0.032986 | 1.000 / 0.000000 | 241.000 / 0.401667 | 46.000 / 0.058899 | 0.123388 | 0.123388 | 4/4 | 59.754 / 88.800 | 0.055 / 0.166 | 0.115 / 0.220 | 0.7533 | 79 | N/A | 0 errors / 633 timeouts |
| V3.4.15-GCA-Starter (run v3415-20261226_004853-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 230.000 / 0.039931 | 1.000 / 0.000000 | 184.000 / 0.306667 | 46.000 / 0.058899 | 0.101374 | 0.101374 | 4/4 | 59.592 / 87.000 | 0.053 / 0.165 | 0.113 / 0.219 | 0.6992 | 75 | N/A | 0 errors / 621 timeouts |
| V3.4.15-GCA-Starter (run v3415-20261226_011415-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 190.000 / 0.032986 | 2.000 / 0.001110 | 100.000 / 0.166667 | 46.000 / 0.058899 | 0.064915 | 0.064915 | 4/4 | 59.318 / 88.500 | 0.055 / 0.166 | 0.114 / 0.222 | 0.7342 | 78 | N/A | 0 errors / 612 timeouts |
| V3.4.15-GCA-Starter (run v3415-20261226_014011-gcastarter) | notebook generic explorer + qwen4-35b-a3b-compact | 170.000 / 0.029514 | 1.000 / 0.000000 | 146.000 / 0.243333 | 46.000 / 0.058899 | 0.082937 | 0.082937 | 4/4 | 59.686 / 87.000 | 0.052 / 0.162 | 0.112 / 0.215 | 0.7100 | 77 | N/A | 0 errors / 562 timeouts |
| V4.5.10-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 50.000 / 0.008681 | 4.000 / 0.003330 | 105.000 / 0.175000 | 29.000 / 0.037132 | 0.056036 | 0.056036 | 4/4 | 59.365 / 89.600 | 0.081 / 0.174 | 0.140 / 0.246 | 0.8817 | 132 | N/A | 0 errors / 1462 timeouts |
| V4.5.11-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 90.000 / 0.015625 | 1.000 / 0.000000 | 104.000 / 0.173333 | 43.000 / 0.055058 | 0.061004 | 0.061004 | 4/4 | 59.599 / 85.100 | 0.077 / 0.172 | 0.136 / 0.235 | 0.9358 | 121 | N/A | 0 errors / 1144 timeouts |
| V4.5.12-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 10.000 / 0.001736 | 1.000 / 0.000000 | 103.000 / 0.171667 | 36.000 / 0.046095 | 0.054874 | 0.054874 | 4/4 | 59.781 / 84.200 | 0.068 / 0.171 | 0.128 / 0.234 | 0.7783 | 129 | 715644 | 0 errors / 1075 timeouts |
| V4.5.13-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 110.000 / 0.019097 | 0.000 / 0.000000 | 105.000 / 0.175000 | 43.000 / 0.055058 | 0.062289 | 0.062289 | 4/4 | 59.426 / 79.600 | 0.064 / 0.169 | 0.124 / 0.223 | 0.7175 | 102 | N/A | 0 errors / 1063 timeouts |
| V4.5.106-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 0.000 / 0.000000 | 1.000 / 0.000000 | 124.000 / 0.206667 | 14.000 / 0.017926 | 0.056148 | 0.056148 | 4/4 | 55.280 / 77.100 | 0.116 / 0.176 | 0.171 / 0.252 | 0.6867 | 116 | 945426 | 0 errors / 2040 timeouts |
| V4.5.135-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 20.000 / 0.003472 | 1.000 / 0.000000 | 164.000 / 0.273333 | 19.000 / 0.024328 | 0.075283 | 0.075283 | 4/4 | 54.500 / 74.600 | 0.136 / 0.224 | 0.190 / 0.297 | 0.6825 | 116 | N/A | 0 errors / 1586 timeouts |
| V4.5.136-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 90.000 / 0.015625 | 1.000 / 0.000000 | 145.000 / 0.241667 | 31.000 / 0.039693 | 0.074246 | 0.074246 | 4/4 | 54.829 / 77.700 | 0.107 / 0.213 | 0.162 / 0.271 | 0.9467 | 89 | N/A | 0 errors / 746 timeouts |
| V4.5.137-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 160.000 / 0.027778 | 1.000 / 0.000000 | 299.000 / 0.498333 | 18.000 / 0.023047 | 0.137290 | 0.137290 | 4/4 | 54.430 / 78.400 | 0.086 / 0.178 | 0.140 / 0.239 | 1.1233 | 97 | N/A | 0 errors / 157 timeouts |
| V4.5.137-GCA-Starter (run 20270101T110139Z) | notebook generic explorer + qwen4-35b-a3b-compact | 50.000 / 0.008681 | 2.000 / 0.001110 | 299.000 / 0.498333 | 30.000 / 0.038412 | 0.136634 | 0.136634 | 4/4 | 54.436 / 76.600 | 0.087 / 0.165 | 0.142 / 0.231 | 1.1875 | 91 | 856631 | 0 errors / 198 timeouts |
| V4.5.137-GCA-Starter (run 20270101T112843Z) | notebook generic explorer + qwen4-35b-a3b-compact | 150.000 / 0.026042 | 1.000 / 0.000000 | 120.000 / 0.200000 | 30.000 / 0.038412 | 0.066113 | 0.066113 | 4/4 | 54.392 / 79.000 | 0.088 / 0.196 | 0.143 / 0.253 | 1.2358 | 100 | 987010 | 0 errors / 172 timeouts |
| V4.5.138-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 200.000 / 0.034722 | 1.000 / 0.000000 | 299.000 / 0.498333 | 18.000 / 0.023047 | 0.139026 | 0.139026 | 4/4 | 54.308 / 75.900 | 0.123 / 0.303 | 0.177 / 0.376 | 0.7675 | 67 | N/A | 0 errors / 1020 timeouts |
| V4.5.140-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 50.000 / 0.008681 | 1.000 / 0.000000 | 299.000 / 0.498333 | 18.000 / 0.023047 | 0.132515 | 0.132515 | 4/4 | 53.802 / 74.500 | 0.090 / 0.211 | 0.144 / 0.262 | 1.0158 | 111 | N/A | 0 errors / 245 timeouts |
| V4.5.142-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 50.000 / 0.008681 | 1.000 / 0.000000 | 166.000 / 0.276667 | 46.000 / 0.058899 | 0.086062 | 0.086062 | 4/4 | 55.408 / 76.900 | 0.103 / 0.215 | 0.159 / 0.270 | 1.6492 | 115 | N/A | 0 errors / 460 timeouts |
| V4.5.142-GCA-Starter (run 20270101T160932Z) | notebook generic explorer + qwen4-35b-a3b-compact | 150.000 / 0.026042 | 2.000 / 0.001110 | 299.000 / 0.498333 | 46.000 / 0.058899 | 0.146096 | 0.146096 | 4/4 | 55.216 / 80.100 | 0.097 / 0.213 | 0.152 / 0.266 | 1.7092 | 116 | N/A | 0 errors / 290 timeouts |
| V4.5.142-GCA-Starter (run 20270101T163232Z) | notebook generic explorer + qwen4-35b-a3b-compact | 30.000 / 0.005208 | 1.000 / 0.000000 | 243.000 / 0.405000 | 36.000 / 0.046095 | 0.114076 | 0.114076 | 4/4 | 54.099 / 75.900 | 0.077 / 0.210 | 0.131 / 0.259 | 1.2117 | 107 | 835471 | 0 errors / 234 timeouts |
| V4.5.142-GCA-Starter (run 20270101T170653Z) | notebook generic explorer + qwen4-35b-a3b-compact | 140.000 / 0.024306 | 1.000 / 0.000000 | 238.000 / 0.396667 | 33.000 / 0.042254 | 0.115806 | 0.115806 | 4/4 | 55.209 / 80.500 | 0.115 / 0.284 | 0.170 / 0.365 | 0.7367 | 147 | N/A | 0 errors / 766 timeouts |
| V4.5.143-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 40.000 / 0.006944 | 1.000 / 0.000000 | 158.000 / 0.263333 | 31.000 / 0.039693 | 0.077493 | 0.077493 | 4/4 | 53.699 / 73.300 | 0.082 / 0.182 | 0.135 / 0.243 | 1.2167 | 82 | N/A | 0 errors / 131 timeouts |
| V4.5.143-GCA-Starter (run 20270101T211402Z) | notebook generic explorer + qwen4-35b-a3b-compact | 60.000 / 0.010417 | 1.000 / 0.000000 | 200.000 / 0.333333 | 31.000 / 0.039693 | 0.095861 | 0.095861 | 4/4 | 53.733 / 72.800 | 0.085 / 0.189 | 0.139 / 0.249 | 1.2383 | 103 | N/A | 0 errors / 127 timeouts |
| V4.5.144-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 90.000 / 0.015625 | 1.000 / 0.000000 | 173.000 / 0.288333 | 31.000 / 0.039693 | 0.085913 | 0.085913 | 4/4 | 53.399 / 70.500 | 0.088 / 0.214 | 0.142 / 0.273 | 1.0450 | 81 | N/A | 0 errors / 333 timeouts |
| V4.5.146-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 80.000 / 0.013889 | 1.000 / 0.000000 | 161.000 / 0.268333 | 31.000 / 0.039693 | 0.080479 | 0.080479 | 4/4 | 53.820 / 71.500 | 0.103 / 0.250 | 0.157 / 0.318 | 0.8458 | 84 | N/A | 0 errors / 1020 timeouts |
| V4.5.147-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 70.000 / 0.012153 | 1.000 / 0.000000 | 169.000 / 0.281667 | 31.000 / 0.039693 | 0.083378 | 0.083378 | 4/4 | 54.097 / 73.800 | 0.092 / 0.212 | 0.146 / 0.270 | 1.1267 | 118 | 1121576 | 0 errors / 257 timeouts |
| V4.5.149-GCA-Starter | notebook generic explorer + qwen4-35b-a3b-compact | 30.000 / 0.005208 | 1.000 / 0.000000 | 299.000 / 0.498333 | 28.000 / 0.035851 | 0.134848 | 0.134848 | 4/4 | 53.741 / 72.300 | 0.086 / 0.193 | 0.140 / 0.259 | 1.1667 | 115 | N/A | 0 errors / 188 timeouts |

### V8.8.8 tactical ablation runs

| Profile / run | Per-game status and normalized score | Recorded aggregate | Tactical summary |
|---|---|---:|---|
| B `20261204_1309` | 4/4 complete: Asteroid 0.000000; Blarglike 0.000000; Cavebots 0.178333; Off Line 0.032010 | 0.052586 | 5,996 requests; 3,671 abstained; 6 dispatches; zero attributed outcomes; recommendation age p95 0.310s |
| C `20261204_1331` | 4/4 complete: Asteroid 0.022569; Blarglike 0.001110; Cavebots 0.081667; Off Line 0.032010 | 0.034339 | 2,031 requests; 1,009 valid; 5 dispatches; zero attributed outcomes; recommendation age p95 0.706s; warmup failed but endpoint later recovered |

Initial B/C attempts `20261204_1242` and `20261204_1301` were partial after a tuple-region prompt crash; the subsequent completed reruns above exercised the correction. Full trace counts show tactical selection changed the CPU-preferred action 728 times in B and 3 times in C, but only 6 and 5 dispatches respectively were reconciled, with no attributed outcome events. C also reported 46 Cavebots action failures while the trace lacks corresponding action-error events; this remains unresolved. These single-seed comparisons show B and C below A (0.053836) and do not establish a tactical benefit. See the [V8.8.8 experiment report](archive/experiments/V8.8.8.md).

Run `20261201_2155` tested the V8.1 lifecycle starvation correction. It restored
3.3983 completed actions/s and raised the aggregate from 0.055141 to 0.086359.
The [V8.1 experiment report](archive/experiments/V8.1.md) documents the score shortfall,
lifecycle evidence and the dispatch confirmation fix validated after launch.

V8.1d/e/f were first run against the same-revision V8.1b control
(`20261202_1817`). V8.1d had the highest matched aggregate (0.130574) and used 17.0%
fewer tokens than control; V8.1e reduced mean/p95 model latency to 4.729/6.469 s but
scored 0.093948; V8.1f scored 0.096057 while recording 5,831 tactical-memory effect
updates and 154 mechanic updates. These are single-seed exploratory results. The
V8.1d repeat scored 0.078280, well below its first run, with zero macros compiled.
Its two-run mean (0.104427) is below the two-run control mean (0.123850), so its first
run's apparent advantage did not reproduce. Full comparisons and ABTI limitations are in the
[V8.1d](archive/experiments/V8.1d.md), [V8.1e](archive/experiments/V8.1e.md), and
[V8.1f](archive/experiments/V8.1f.md) experiment records.

The second matched pair (`V8.1b-control-run2`, `20261203_0540`; `V8.1f-run2`,
`20261203_0617`) scored 0.143992 and 0.117481 respectively. V8.1f had higher action
throughput (3.3742 vs 3.1975 actions/s) but lower aggregate and token efficiency.
Across two seed-67 runs per profile, mean aggregates were 0.123850 for the V8.1b
control and 0.106769 for V8.1f. The repeats are not independent-seed validation.
See the [control run 2 report](archive/experiments/V8.1b-control-run2.md) and updated
[V8.1f report](archive/experiments/V8.1f.md). The V8.1f-run2 ABTI analysis used GPT-6-Luna
medium; ABTI defaults are now GPT-6-Luna medium.

V8.8.8 is the current canonical profile and defaults to one four-game,
300-second run at seed 67. It retains GPT-6-Luna medium, V8.1b coaching,
objective-reward coach mode and the implemented visual, reward and tactical
capabilities. The matched A/B/C tactical profiles use identical game, seed,
duration and strategic settings. The local SGLang/Qwen BF16 structured multimodal
smoke passed with HF access disabled; its game-level effectiveness is reported in
[`V8.8.8`](archive/experiments/V8.8.8.md). Additional
repetitions are requested explicitly with `--runs N`. Historical result rows
remain unchanged.

## Metric definitions and historical availability

- Screenshot latency is the time from requesting the visual observation until the
  screenshot is persisted and available to the agent, including the agent-owned copy.
- Decision latency is the agent's decision operation: model request/response for a
  VLM, or the corresponding policy/controller decision interval for CPU and hybrid
  agents.
- Observation-to-action latency runs from screenshot capture start to scheduling the
  first successfully returned high-level action for that observation. Skips have no
  observation-to-action sample.
- Actions/s is completed, successful high-level action commands divided by active
  episode seconds. Low-level keydown/up and mouse events are not counted separately.
- A score is covered only when a finite evaluator raw score is available. Missing
  normalized scores contribute zero to the official aggregate, but remain uncovered.
- CPU-only agents report zero model calls/tokens. If a backend does not expose token
  accounting, record tokens as N/A rather than estimating them.
- The V1 historical artifact contains per-game screenshot means and per-decision
  inference traces, so its weighted screenshot mean and decision mean/p95 are
  recoverable. It did not persist screenshot p95, observation-to-action samples or
  effective action counts; those cells are N/A rather than reconstructed estimates.

## Update protocol

Run the standard benchmark once for each version with the configuration in
`AGENTS.md`. Supply `--benchmark-version <label>` to the GGA benchmark runner; after
it writes the run artifacts, the runner appends one row here. The append refuses a
duplicate version label to protect historical results. Retain detailed raw scores,
metric samples, traces, screenshots and recordings under the version-specific
`data/experiments/<version>/<run-id>/` directory. Compare the new row with the prior result and describe configuration, scoring
limits and experimental evidence in the ABTI report.
