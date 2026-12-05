# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E14` / `V889E14-20261205T003915Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 130.0 | 0.022569444444444444 | 66.604 | 5 | 1 | 0 |
| blarglike | partial | 2.0 | 0.0011098779134295228 | 66.407 | 3 | 1 | 0 |
| cavebots | partial | 31.0 | 0.051666666666666666 | 75.006 | 5 | 1 | 0 |
| off_line | partial | 25.0 | 0.03201024327784891 | 49.804 | 4 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.026839058075597385 | 0.026839058075597385 | 0.026839058075597385 | 0.026839058075597385 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 31.0 | 31.0 | 31.0 | 31.0 | None |
| cavebots | normalized_score | 1 | 0.051666666666666666 | 0.051666666666666666 | 0.051666666666666666 | 0.051666666666666666 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 66.3998}`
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
- physical_inputs: `281`
- held_input_control_s: `3.5979919999999974`
- dispatch_rate_hz: `4.231940457651981`
- dispatched_actions: `157`
- completed_actions: `140`
- cancelled_actions: `176`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4001000000000001, "uncertain": 64.8}`
- lifecycle_state_percent: `{"title": 2.11, "uncertain": 97.89}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4001000000000001`
- longest_lifecycle_without_input_s: `1.0004`
- cpu_suppressed_by_lifecycle: `1`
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
- physical_inputs: `283`
- held_input_control_s: `7.934196999999957`
- dispatch_rate_hz: `4.274918013719013`
- dispatched_actions: `141`
- completed_actions: `140`
- cancelled_actions: `185`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 74.80030000000001}`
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
- physical_inputs: `252`
- held_input_control_s: `17.310262999999992`
- dispatch_rate_hz: `3.3689704453057003`
- dispatched_actions: `107`
- completed_actions: `66`
- cancelled_actions: `260`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 45.401300000000006, "title": 4.2005}`
- lifecycle_state_percent: `{"recovery_exhausted": 91.53, "title": 8.47}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2005`
- longest_lifecycle_without_input_s: `1.2002`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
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
- physical_inputs: `231`
- held_input_control_s: `52.15945799999999`
- dispatch_rate_hz: `4.657089057251954`
- dispatched_actions: `57`
- completed_actions: `56`
- cancelled_actions: `18`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.026839058075597385**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 520, "mean": 0.012709, "p95": 0.027713}, "decision_latency_s": {"count": 1285, "mean": 0.008587, "p95": 0.016893}, "observation_to_action_latency_s": {"count": 402, "mean": 0.26679, "p95": 0.318525}, "screenshot_capture_latency_s": {"count": 1289, "mean": 0.056649, "p95": 0.108699}}` |
| effective_actions | `402` |
| effective_actions_per_s | `1.559221` |
| model_calls | `17` |
| tokens | `{"completion_tokens": 10256, "prompt_tokens": 233565, "total_tokens": 243821}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `257.821` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 2, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 2, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 1}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 2, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E14-20261205T003915Z_r01/asteroid_capitalist | 9.853331 | 9.803645 | `{"rgb_color_analysis": 9.802289}` | 0.067701 | 0 | `{"rgb_color_analysis": 0}` |
| V889E14-20261205T003915Z_r01/blarglike | 11.18688 | 11.094816 | `{"rgb_color_analysis": 11.095706}` | 0.057254 | 0 | `{"rgb_color_analysis": 0}` |
| V889E14-20261205T003915Z_r01/cavebots | 11.782358 | 12.329282 | `{"rgb_color_analysis": 12.34729}` | 0.053936 | 0 | `{"rgb_color_analysis": 0}` |
| V889E14-20261205T003915Z_r01/off_line | 19.991401 | 19.981931 | `{"rgb_color_analysis": 19.15331}` | 0.017149 | 0 | `{"rgb_color_analysis": 38}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E14-20261205T003915Z_r01/asteroid_capitalist | 0.0750701314916151 | 0.0750701314916151 | 1.5764727613239171 | 1.5764727613239171 |
| V889E14-20261205T003915Z_r01/blarglike | 0.0451757832115379 | 0.0451757832115379 | 1.8672657060769 | 1.8672657060769 |
| V889E14-20261205T003915Z_r01/cavebots | 0.06666174088396289 | 0.06666174088396289 | 1.5732170848615243 | 1.5732170848615243 |
| V889E14-20261205T003915Z_r01/off_line | 0.08031431343402835 | 0.08031431343402835 | 2.6302937649644287 | 2.6302937649644287 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `478`; valid / invalid / expired / abstained `315` / `415` / `0` / `0`; errors `163`.
Latency mean / p95 / p99 `0.406147` / `0.450685` / `0.458031` seconds; recommendation age mean / p95 `0.646331` / `0.727242` seconds.
CPU agreement `0`; accepted / selected / dispatched `311` / `13` / `5`; text / image / output tokens `78084` / `35820` / `38366`.
Proposal kinds `{"action": 61}`; CPU decisions changed by tactical input `5` / `61` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"overview": 478}`; validated visual findings `311`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.207439 / 0.237344 / 0.237344; capture_to_arbitration_s 0.646331 / 0.727242 / 0.875533; capture_to_completion_s 0.533819 / 0.663642 / 0.699797; inference_s 0.391532 / 0.427323 / 0.434736; preprocessing_s 0.014658 / 0.024063 / 0.026335; queue_wait_s 0.076373 / 0.181419 / 0.190652
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `74.147 MiB` (77749008 bytes)
- Bytes by category: `{"other": 2342, "recording": 0, "run_metadata": 3870718, "screenshots": 50303534, "trace": 23572414}`
- Instrumentation total / mean per decision: `0.583751 s` / `0.454281 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E13 | 300.0 | 300.0 | incomplete_reference | False | 0.036387977486128896 | -0.009548919410531511 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.1421169419244026 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
