# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E05` / `V889R05-20261205T021539Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 120.0 | 0.020833333333333332 | 300.0 | 29 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 171.0 | 0.285 | 300.0 | 29 | 0 | 0 |
| off_line | complete | 36.0 | 0.046094750320102434 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.08798202091335894 | 0.08798202091335894 | 0.08798202091335894 | 0.08798202091335894 | None |
| asteroid_capitalist | raw_score | 1 | 120.0 | 120.0 | 120.0 | 120.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.020833333333333332 | 0.020833333333333332 | 0.020833333333333332 | 0.020833333333333332 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 171.0 | 171.0 | 171.0 | 171.0 | None |
| cavebots | normalized_score | 1 | 0.285 | 0.285 | 0.285 | 0.285 | None |
| off_line | raw_score | 1 | 36.0 | 36.0 | 36.0 | 36.0 | None |
| off_line | normalized_score | 1 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.601}`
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
- score_resets: `[{"from": 80.0, "time_s": 133.111, "to": 0.0}, {"from": 120.0, "time_s": 191.491, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1645`
- held_input_control_s: `128.25720399999997`
- dispatch_rate_hz: `5.490635879052473`
- dispatched_actions: `609`
- completed_actions: `567`
- cancelled_actions: `568`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4005, "uncertain": 298.1996}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4005`
- longest_lifecycle_without_input_s: `1.0007`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `8`
- score_resets: `[{"from": 1.0, "time_s": 37.22, "to": 0.0}, {"from": 1.0, "time_s": 67.439, "to": 0.0}, {"from": 1.0, "time_s": 99.643, "to": 0.0}, {"from": 1.0, "time_s": 139.964, "to": 0.0}, {"from": 1.0, "time_s": 185.242, "to": 0.0}, {"from": 1.0, "time_s": 224.547, "to": 0.0}, {"from": 1.0, "time_s": 258.8, "to": 0.0}, {"from": 1.0, "time_s": 297.041, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1383`
- held_input_control_s: `39.08837599999979`
- dispatch_rate_hz: `4.616153332392079`
- dispatched_actions: `691`
- completed_actions: `690`
- cancelled_actions: `803`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6}`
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
- score_resets: `[{"from": 171.0, "time_s": 257.072, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1392`
- held_input_control_s: `215.5198970000001`
- dispatch_rate_hz: `4.646194926568758`
- dispatched_actions: `499`
- completed_actions: `361`
- cancelled_actions: `507`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 86.99930000000003, "recovery_exhausted": 208.4, "title": 4.2002}`
- lifecycle_state_percent: `{"active": 29.04, "recovery_exhausted": 69.56, "title": 1.4}`
- lifecycle_transitions: `3`
- active_gameplay_s: `86.99930000000003`
- lifecycle_owned_s: `4.2002`
- longest_lifecycle_without_input_s: `1.2001`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [209.57057471491862], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 1}`
- recognized_signatures: `1`
- action_rejections: `0`
- time_to_first_active_s: `212.8011`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `12`
- score_resets: `[{"from": 36.0, "time_s": 34.074, "to": 2.0}, {"from": 24.0, "time_s": 52.109, "to": 0.0}, {"from": 1.0, "time_s": 103.212, "to": 0.0}, {"from": 6.0, "time_s": 125.253, "to": 2.0}, {"from": 6.0, "time_s": 144.29, "to": 0.0}, {"from": 36.0, "time_s": 164.329, "to": 0.0}, {"from": 14.0, "time_s": 185.368, "to": 4.0}, {"from": 4.0, "time_s": 206.412, "to": 1.0}, {"from": 5.0, "time_s": 212.424, "to": 2.0}, {"from": 14.0, "time_s": 245.486, "to": 3.0}, {"from": 8.0, "time_s": 266.526, "to": 1.0}, {"from": 24.0, "time_s": 289.571, "to": 3.0}]`
- score_gained_per_active_second: `0.1379321442816206`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1499`
- held_input_control_s: `375.866647`
- dispatch_rate_hz: `5.00334613375523`
- dispatched_actions: `322`
- completed_actions: `321`
- cancelled_actions: `6`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.08798202091335894**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2299, "mean": 0.011744, "p95": 0.025698}, "decision_latency_s": {"count": 5996, "mean": 0.007324, "p95": 0.016809}, "observation_to_action_latency_s": {"count": 1938, "mean": 0.261845, "p95": 0.314946}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.052713, "p95": 0.105704}}` |
| effective_actions | `1939` |
| effective_actions_per_s | `1.615833` |
| model_calls | `117` |
| tokens | `{"completion_tokens": 38319, "prompt_tokens": 1853375, "total_tokens": 1891694}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 25}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 3, "minimal_coaching": 1, "strategy_reassessment": 24}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 3}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 24}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 25}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 12, "minimal_coaching": 1, "strategy_reassessment": 17}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 12}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 17}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R05-20261205T021539Z_r01/asteroid_capitalist | 9.931841 | 9.953738 | `{"rgb_color_analysis": 9.961152}` | 0.061042 | 0 | `{"rgb_color_analysis": 0}` |
| V889R05-20261205T021539Z_r01/blarglike | 11.27086 | 11.264771 | `{"rgb_color_analysis": 11.268543}` | 0.054823 | 0 | `{"rgb_color_analysis": 0}` |
| V889R05-20261205T021539Z_r01/cavebots | 11.173994 | 11.342161 | `{"rgb_color_analysis": 11.342255}` | 0.054206 | 0 | `{"rgb_color_analysis": 0}` |
| V889R05-20261205T021539Z_r01/off_line | 19.999365 | 19.997874 | `{"rgb_color_analysis": 19.171788}` | 0.023076 | 0 | `{"rgb_color_analysis": 244}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R05-20261205T021539Z_r01/asteroid_capitalist | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R05-20261205T021539Z_r01/blarglike | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R05-20261205T021539Z_r01/cavebots | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R05-20261205T021539Z_r01/off_line | 0.1 | 0.1 | 0.0 | 0.0 |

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

- Total: `145.546 MiB` (152615975 bytes)
- Bytes by category: `{"other": 2348, "recording": 0, "run_metadata": 14381163, "screenshots": 48903980, "trace": 89328484}`
- Instrumentation total / mean per decision: `2.012787 s` / `0.335688 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E04 | 300.0 | 300.0 | historical_context | False | 0.06824561637501779 | 0.01973640453834115 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.08097397908664106 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
