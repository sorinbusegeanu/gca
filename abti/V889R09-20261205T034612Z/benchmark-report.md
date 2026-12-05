# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E09` / `V889R09-20261205T034612Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 190.0 | 0.03298611111111111 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 12 | 0 | 0 |
| cavebots | complete | 110.0 | 0.18333333333333332 | 300.0 | 22 | 0 | 0 |
| off_line | complete | 42.0 | 0.05377720870678617 | 300.0 | 25 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06780163276616503 | 0.06780163276616503 | 0.06780163276616503 | 0.06780163276616503 | None |
| asteroid_capitalist | raw_score | 1 | 190.0 | 190.0 | 190.0 | 190.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.03298611111111111 | 0.03298611111111111 | 0.03298611111111111 | 0.03298611111111111 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 110.0 | 110.0 | 110.0 | 110.0 | None |
| cavebots | normalized_score | 1 | 0.18333333333333332 | 0.18333333333333332 | 0.18333333333333332 | 0.18333333333333332 | None |
| off_line | raw_score | 1 | 42.0 | 42.0 | 42.0 | 42.0 | None |
| off_line | normalized_score | 1 | 0.05377720870678617 | 0.05377720870678617 | 0.05377720870678617 | 0.05377720870678617 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5999}`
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
- score_resets: `[{"from": 180.0, "time_s": 165.533, "to": 0.0}, {"from": 50.0, "time_s": 243.184, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1157`
- held_input_control_s: `65.52909999999981`
- dispatch_rate_hz: `3.8618170433301215`
- dispatched_actions: `599`
- completed_actions: `551`
- cancelled_actions: `692`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.7999999999999999, "uncertain": 298.80060000000003}`
- lifecycle_state_percent: `{"title": 0.27, "uncertain": 99.73}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.7999999999999999`
- longest_lifecycle_without_input_s: `0.3982999999999999`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 2.0, "time_s": 92.729, "to": 0.0}, {"from": 2.0, "time_s": 262.072, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1195`
- held_input_control_s: `33.582659999999805`
- dispatch_rate_hz: `3.988643547442828`
- dispatched_actions: `597`
- completed_actions: `596`
- cancelled_actions: `900`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6008}`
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
- score_reset_count: `1`
- score_resets: `[{"from": 106.0, "time_s": 189.498, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1311`
- held_input_control_s: `189.47620300000025`
- dispatch_rate_hz: `4.375822761487953`
- dispatched_actions: `493`
- completed_actions: `374`
- cancelled_actions: `476`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4005, "title": 4.1999}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1999`
- longest_lifecycle_without_input_s: `1.2003`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `5`
- score_resets: `[{"from": 36.0, "time_s": 70.146, "to": 2.0}, {"from": 42.0, "time_s": 125.254, "to": 1.0}, {"from": 6.0, "time_s": 170.344, "to": 0.0}, {"from": 4.0, "time_s": 205.416, "to": 2.0}, {"from": 8.0, "time_s": 246.493, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1448`
- held_input_control_s: `373.68921199999966`
- dispatch_rate_hz: `4.833104361676419`
- dispatched_actions: `310`
- completed_actions: `310`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06780163276616503**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2166, "mean": 0.011785, "p95": 0.025796}, "decision_latency_s": {"count": 5996, "mean": 0.007568, "p95": 0.016596}, "observation_to_action_latency_s": {"count": 1831, "mean": 0.264856, "p95": 0.314744}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.056539, "p95": 0.105677}}` |
| effective_actions | `1831` |
| effective_actions_per_s | `1.525833` |
| model_calls | `83` |
| tokens | `{"completion_tokens": 42636, "prompt_tokens": 1233273, "total_tokens": 1275909}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 7, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 14}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 14}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 2}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 2}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 8, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 11}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 8}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 11}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 11, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 6}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 11}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 6}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R09-20261205T034612Z_r01/asteroid_capitalist | 9.972635 | 9.966651 | `{"rgb_color_analysis": 9.966643}` | 0.06127 | 0 | `{"rgb_color_analysis": 0}` |
| V889R09-20261205T034612Z_r01/blarglike | 11.289924 | 11.279455 | `{"rgb_color_analysis": 11.28419}` | 0.055387 | 0 | `{"rgb_color_analysis": 0}` |
| V889R09-20261205T034612Z_r01/cavebots | 11.241932 | 11.404597 | `{"rgb_color_analysis": 11.40475}` | 0.053699 | 0 | `{"rgb_color_analysis": 0}` |
| V889R09-20261205T034612Z_r01/off_line | 20.001716 | 19.998177 | `{"rgb_color_analysis": 19.160562}` | 0.037577 | 0 | `{"rgb_color_analysis": 248}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R09-20261205T034612Z_r01/asteroid_capitalist | 0.08 | 0.08 | 0.0 | 0.0 |
| V889R09-20261205T034612Z_r01/blarglike | 0.04 | 0.04 | 0.0 | 0.0 |
| V889R09-20261205T034612Z_r01/cavebots | 0.07333333333333333 | 0.07333333333333333 | 0.0 | 0.0 |
| V889R09-20261205T034612Z_r01/off_line | 0.08333333333333333 | 0.08333333333333333 | 0.0 | 0.0 |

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

- Total: `152.903 MiB` (160330063 bytes)
- Bytes by category: `{"other": 2348, "recording": 0, "run_metadata": 18999485, "screenshots": 50357143, "trace": 90971087}`
- Instrumentation total / mean per decision: `2.022421 s` / `0.337295 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E08 | 300.0 | 300.0 | historical_context | False | 0.0893188264689145 | -0.02151719370274946 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10115436723383496 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
