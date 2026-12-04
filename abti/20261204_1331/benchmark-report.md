# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.8-C` / `20261204_1331`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `a59a884505a78e94d021061784bc4862654be6d7`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 130.0 | 0.022569444444444444 | 300.0 | 27 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 19 | 0 | 0 |
| cavebots | complete | 49.0 | 0.08166666666666667 | 300.0 | 29 | 46 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.03433905807559739 | 0.03433905807559739 | 0.03433905807559739 | 0.03433905807559739 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 49.0 | 49.0 | 49.0 | 49.0 | None |
| cavebots | normalized_score | 1 | 0.08166666666666667 | 0.08166666666666667 | 0.08166666666666667 | 0.08166666666666667 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6003}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 70.0, "time_s": 172.708, "to": 0.0}, {"from": 130.0, "time_s": 242.329, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `12`
- dispatch_rate_hz: `0.040053364432545625`
- dispatched_actions: `4`
- completed_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4007, "uncertain": 298.1997}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4007`
- longest_lifecycle_without_input_s: `1.0005`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `31`
- dispatch_rate_hz: `0.10347115691434325`
- dispatched_actions: `15`
- completed_actions: `14`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5993}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3`
- dispatch_rate_hz: `0.010013374530581345`
- dispatched_actions: `1`
- completed_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4013, "title": 4.199300000000001}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.199300000000001`
- longest_lifecycle_without_input_s: `1.2000000000000002`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 25.0, "time_s": 25.058, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `22`
- dispatch_rate_hz: `0.07343109459727384`
- dispatched_actions: `11`
- completed_actions: `11`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.03433905807559739**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 32, "mean": 0.010679, "p95": 0.022826}, "decision_latency_s": {"count": 5996, "mean": 0.008984, "p95": 0.01536}, "observation_to_action_latency_s": {"count": 28, "mean": 0.264863, "p95": 0.325475}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.057221, "p95": 0.104366}}` |
| effective_actions | `28` |
| effective_actions_per_s | `0.023333` |
| model_calls | `106` |
| tokens | `{"completion_tokens": 38650, "prompt_tokens": 1639847, "total_tokens": 1678497}` |
| execution_errors | `46` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 19}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 19}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 10}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 10}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 21}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 21}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 15, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 8}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 15}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 8}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_1331_r01/asteroid_capitalist | 9.713933 | 9.708802 | `{"rgb_color_analysis": 9.707447}` | 0.063688 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1331_r01/blarglike | 11.0426 | 11.022403 | `{"rgb_color_analysis": 11.023505}` | 0.055924 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1331_r01/cavebots | 12.54245 | 12.657886 | `{"rgb_color_analysis": 12.666676}` | 0.049736 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_1331_r01/off_line | 20.002357 | 20.001441 | `{"rgb_color_analysis": 19.138047}` | 0.038191 | 0 | `{"rgb_color_analysis": 254}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_1331_r01/asteroid_capitalist | 0.09 | 0.09 | 1.4533333333333334 | 1.4533333333333334 |
| 20261204_1331_r01/blarglike | 0.06333333333333334 | 0.06333333333333334 | 1.4933333333333334 | 1.4933333333333334 |
| 20261204_1331_r01/cavebots | 0.09666666666666666 | 0.09666666666666666 | 1.3633333333333333 | 1.3633333333333333 |
| 20261204_1331_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 2.46 | 2.46 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `ValueError: tactical structured warmup must safely abstain`.
Requests `2031`; valid / invalid / expired / abstained `1009` / `1283` / `0` / `0`; errors `1022`.
Latency mean / p95 / p99 `0.379974` / `0.448838` / `0.461067` seconds; recommendation age mean / p95 `0.625528` / `0.706349` seconds.
CPU agreement `0`; accepted / selected / dispatched `1004` / `598` / `5`; text / image / output tokens `283854` / `180112` / `117798`.
Proposal kinds `{"action": 192}`; CPU decisions changed by tactical input `3` / `747` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"crop": 2068, "overview": 2031}`; validated visual findings `450`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.001604 / 0.001607 / 0.001607; capture_to_arbitration_s 0.625528 / 0.706349 / 0.864558; capture_to_completion_s 0.518894 / 0.645099 / 0.694278; inference_s 0.369689 / 0.431607 / 0.442117; preprocessing_s 0.010765 / 0.015247 / 0.025323; queue_wait_s 0.087581 / 0.185467 / 0.193287
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `153.339 MiB` (160787099 bytes)
- Bytes by category: `{"other": 2349, "recording": 0, "run_metadata": 15705125, "screenshots": 48294804, "trace": 96784821}`
- Instrumentation total / mean per decision: `2.598213 s` / `0.433324 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.8-B | 300.0 | 300.0 | historical_context | False | 0.05258589415279556 | -0.018246836077198174 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.1346169419244026 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
