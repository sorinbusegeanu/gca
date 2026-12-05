# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E10` / `V889R10-20261205T040724Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 130.0 | 0.022569444444444444 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 13 | 0 | 0 |
| cavebots | complete | 201.0 | 0.335 | 300.0 | 18 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 25 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.09739492193057335 | 0.09739492193057335 | 0.09739492193057335 | 0.09739492193057335 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 201.0 | 201.0 | 201.0 | 201.0 | None |
| cavebots | normalized_score | 1 | 0.335 | 0.335 | 0.335 | 0.335 | None |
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
- score_reset_count: `3`
- score_resets: `[{"from": 100.0, "time_s": 114.932, "to": 0.0}, {"from": 120.0, "time_s": 196.541, "to": 0.0}, {"from": 130.0, "time_s": 264.129, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1691`
- held_input_control_s: `162.39003000000022`
- dispatch_rate_hz: `5.644186604619555`
- dispatched_actions: `581`
- completed_actions: `504`
- cancelled_actions: `555`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4009999999999998, "uncertain": 298.2006}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4009999999999998`
- longest_lifecycle_without_input_s: `1.0008`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 1.0, "time_s": 86.68, "to": 0.0}, {"from": 1.0, "time_s": 164.284, "to": 0.0}, {"from": 1.0, "time_s": 239.865, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1233`
- held_input_control_s: `34.78274800000055`
- dispatch_rate_hz: `4.115465337968822`
- dispatched_actions: `616`
- completed_actions: `615`
- cancelled_actions: `878`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6002}`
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
- physical_inputs: `1235`
- held_input_control_s: `179.91146400000048`
- dispatch_rate_hz: `4.122160132069338`
- dispatched_actions: `535`
- completed_actions: `428`
- cancelled_actions: `548`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4006, "title": 4.1997}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1997`
- longest_lifecycle_without_input_s: `1.1998000000000002`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 25.0, "time_s": 80.162, "to": 2.0}, {"from": 12.0, "time_s": 120.235, "to": 1.0}, {"from": 12.0, "time_s": 143.284, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1363`
- held_input_control_s: `374.29999600000025`
- dispatch_rate_hz: `4.549394643463308`
- dispatched_actions: `288`
- completed_actions: `288`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.09739492193057335**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2203, "mean": 0.011936, "p95": 0.025924}, "decision_latency_s": {"count": 5996, "mean": 0.007561, "p95": 0.01695}, "observation_to_action_latency_s": {"count": 1835, "mean": 0.264431, "p95": 0.312104}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.056524, "p95": 0.103815}}` |
| effective_actions | `1835` |
| effective_actions_per_s | `1.529167` |
| model_calls | `80` |
| tokens | `{"completion_tokens": 43275, "prompt_tokens": 1181000, "total_tokens": 1224275}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 17}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 17}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 7, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 9}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 9}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 13, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 4}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 13}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R10-20261205T040724Z_r01/asteroid_capitalist | 9.9463 | 9.949794 | `{"rgb_color_analysis": 9.949722}` | 0.063735 | 0 | `{"rgb_color_analysis": 0}` |
| V889R10-20261205T040724Z_r01/blarglike | 11.272364 | 11.247733 | `{"rgb_color_analysis": 11.247897}` | 0.055589 | 0 | `{"rgb_color_analysis": 0}` |
| V889R10-20261205T040724Z_r01/cavebots | 11.375233 | 11.455821 | `{"rgb_color_analysis": 11.456438}` | 0.052542 | 0 | `{"rgb_color_analysis": 0}` |
| V889R10-20261205T040724Z_r01/off_line | 20.002313 | 19.998265 | `{"rgb_color_analysis": 19.157233}` | 0.036698 | 0 | `{"rgb_color_analysis": 248}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R10-20261205T040724Z_r01/asteroid_capitalist | 0.08 | 0.08 | 0.0 | 0.0 |
| V889R10-20261205T040724Z_r01/blarglike | 0.043333333333333335 | 0.043333333333333335 | 0.0 | 0.0 |
| V889R10-20261205T040724Z_r01/cavebots | 0.06 | 0.06 | 0.0 | 0.0 |
| V889R10-20261205T040724Z_r01/off_line | 0.08333333333333333 | 0.08333333333333333 | 0.0 | 0.0 |

## Tactical VLM

Server `disabled`; warm-up `disabled`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
Proposal kinds `{}`; CPU decisions changed by tactical input `0` / `0` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s None / None / None; capture_to_completion_s None / None / None; inference_s None / None / None; preprocessing_s None / None / None; queue_wait_s None / None / None
GPU telemetry available: `False`.

## Artifact and instrumentation footprint

- Total: `138.228 MiB` (144943076 bytes)
- Bytes by category: `{"other": 2357, "recording": 0, "run_metadata": 14506102, "screenshots": 43408466, "trace": 87026151}`
- Instrumentation total / mean per decision: `1.941107 s` / `0.323734 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E09 | 300.0 | 300.0 | historical_context | False | 0.06780163276616503 | 0.029593289164408315 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.07156107806942665 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
