# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E13` / `V889E13-20261205T002515Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 30.0 | 0.005208333333333333 | 36.207 | 2 | 1 | 0 |
| blarglike | partial | 1.0 | 0.0 | 72.206 | 3 | 1 | 0 |
| cavebots | complete | 65.0 | 0.10833333333333334 | 300.0 | 28 | 0 | 0 |
| off_line | partial | 25.0 | 0.03201024327784891 | 66.002 | 6 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.036387977486128896 | 0.036387977486128896 | 0.036387977486128896 | 0.036387977486128896 | None |
| asteroid_capitalist | raw_score | 1 | 30.0 | 30.0 | 30.0 | 30.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.005208333333333333 | 0.005208333333333333 | 0.005208333333333333 | 0.005208333333333333 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 65.0 | 65.0 | 65.0 | 65.0 | None |
| cavebots | normalized_score | 1 | 0.10833333333333334 | 0.10833333333333334 | 0.10833333333333334 | 0.10833333333333334 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 36.0001}`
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
- physical_inputs: `204`
- held_input_control_s: `1.6481080000000103`
- dispatch_rate_hz: `5.666650925969649`
- dispatched_actions: `89`
- completed_actions: `73`
- cancelled_actions: `105`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3996, "uncertain": 70.6}`
- lifecycle_state_percent: `{"title": 1.94, "uncertain": 98.06}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3996`
- longest_lifecycle_without_input_s: `0.9999`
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
- physical_inputs: `305`
- held_input_control_s: `8.608621000000024`
- dispatch_rate_hz: `4.2361346451924735`
- dispatched_actions: `152`
- completed_actions: `151`
- cancelled_actions: `203`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.60020000000003}`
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
- physical_inputs: `1416`
- held_input_control_s: `120.33057300000002`
- dispatch_rate_hz: `4.726298580575046`
- dispatched_actions: `623`
- completed_actions: `452`
- cancelled_actions: `734`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 61.6002, "title": 4.2002}`
- lifecycle_state_percent: `{"recovery_exhausted": 93.62, "title": 6.38}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2002`
- longest_lifecycle_without_input_s: `1.2002000000000002`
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
- physical_inputs: `318`
- held_input_control_s: `81.76171600000005`
- dispatch_rate_hz: `4.832797369012955`
- dispatched_actions: `66`
- completed_actions: `66`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.036387977486128896**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 1116, "mean": 0.012089, "p95": 0.024888}, "decision_latency_s": {"count": 2368, "mean": 0.009266, "p95": 0.019911}, "observation_to_action_latency_s": {"count": 742, "mean": 0.263767, "p95": 0.304204}, "screenshot_capture_latency_s": {"count": 2371, "mean": 0.055845, "p95": 0.096324}}` |
| effective_actions | `742` |
| effective_actions_per_s | `1.564031` |
| model_calls | `39` |
| tokens | `{"completion_tokens": 15661, "prompt_tokens": 648995, "total_tokens": 664656}` |
| execution_errors | `3` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `474.415` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 21}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 21}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 4, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 4}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E13-20261205T002515Z_r01/asteroid_capitalist | 9.971779 | 9.995141 | `{"rgb_color_analysis": 9.99503}` | 0.063698 | 0 | `{"rgb_color_analysis": 0}` |
| V889E13-20261205T002515Z_r01/blarglike | 11.214788 | 11.107667 | `{"rgb_color_analysis": 11.110224}` | 0.055332 | 0 | `{"rgb_color_analysis": 0}` |
| V889E13-20261205T002515Z_r01/cavebots | 12.452353 | 12.567249 | `{"rgb_color_analysis": 12.57681}` | 0.049773 | 0 | `{"rgb_color_analysis": 0}` |
| V889E13-20261205T002515Z_r01/off_line | 20.007712 | 19.990546 | `{"rgb_color_analysis": 19.154032}` | 0.034093 | 0 | `{"rgb_color_analysis": 52}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E13-20261205T002515Z_r01/asteroid_capitalist | 0.05523763037947377 | 0.05523763037947377 | 2.4856933670763195 | 2.4856933670763195 |
| V889E13-20261205T002515Z_r01/blarglike | 0.041547677616068875 | 0.041547677616068875 | 2.4928606569641323 | 2.4928606569641323 |
| V889E13-20261205T002515Z_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 2.5 | 2.5 |
| V889E13-20261205T002515Z_r01/off_line | 0.09090584813631056 | 0.09090584813631056 | 2.4999108237485403 | 2.4999108237485403 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `ValueError: tactical response must be a JSON object`.
Requests `1185`; valid / invalid / expired / abstained `0` / `1185` / `0` / `0`; errors `1185`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
Proposal kinds `{}`; CPU decisions changed by tactical input `0` / `0` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"overview": 1185}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s None / None / None; capture_to_completion_s None / None / None; inference_s None / None / None; preprocessing_s 0.012296 / 0.017438 / 0.018659; queue_wait_s None / None / None
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `99.585 MiB` (104422204 bytes)
- Bytes by category: `{"other": 2346, "recording": 0, "run_metadata": 6206675, "screenshots": 50214344, "trace": 47998839}`
- Instrumentation total / mean per decision: `1.204733 s` / `0.508756 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E12 | 300.0 | 300.0 | incomplete_reference | False | 0.030395326504481436 | 0.00599265098164746 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.1325680225138711 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
