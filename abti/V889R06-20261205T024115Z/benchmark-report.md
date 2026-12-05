# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E06` / `V889R06-20261205T024115Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 150.0 | 0.026041666666666668 | 300.0 | 28 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 160.0 | 0.26666666666666666 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.08117964415279556 | 0.08117964415279556 | 0.08117964415279556 | 0.08117964415279556 | None |
| asteroid_capitalist | raw_score | 1 | 150.0 | 150.0 | 150.0 | 150.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.026041666666666668 | 0.026041666666666668 | 0.026041666666666668 | 0.026041666666666668 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 160.0 | 160.0 | 160.0 | 160.0 | None |
| cavebots | normalized_score | 1 | 0.26666666666666666 | 0.26666666666666666 | 0.26666666666666666 | 0.26666666666666666 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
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
- score_reset_count: `3`
- score_resets: `[{"from": 30.0, "time_s": 109.057, "to": 0.0}, {"from": 150.0, "time_s": 189.661, "to": 0.0}, {"from": 130.0, "time_s": 263.298, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1434`
- held_input_control_s: `74.92892700000031`
- dispatch_rate_hz: `4.786393025617883`
- dispatched_actions: `638`
- completed_actions: `565`
- cancelled_actions: `655`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4002000000000001, "uncertain": 298.2013}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4002000000000001`
- longest_lifecycle_without_input_s: `0.9989`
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
- physical_inputs: `1346`
- held_input_control_s: `37.84273699999966`
- dispatch_rate_hz: `4.492634382671649`
- dispatched_actions: `673`
- completed_actions: `673`
- cancelled_actions: `819`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6012}`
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
- score_resets: `[{"from": 105.0, "time_s": 140.044, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1225`
- held_input_control_s: `225.21920700000013`
- dispatch_rate_hz: `4.088768669818412`
- dispatched_actions: `466`
- completed_actions: `354`
- cancelled_actions: `448`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.3995, "title": 4.2001}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2001`
- longest_lifecycle_without_input_s: `1.2007999999999999`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `11`
- score_resets: `[{"from": 25.0, "time_s": 20.046, "to": 2.0}, {"from": 6.0, "time_s": 32.071, "to": 1.0}, {"from": 6.0, "time_s": 55.115, "to": 1.0}, {"from": 6.0, "time_s": 94.193, "to": 3.0}, {"from": 14.0, "time_s": 114.237, "to": 0.0}, {"from": 2.0, "time_s": 136.277, "to": 1.0}, {"from": 6.0, "time_s": 156.316, "to": 0.0}, {"from": 3.0, "time_s": 173.351, "to": 2.0}, {"from": 4.0, "time_s": 208.419, "to": 3.0}, {"from": 12.0, "time_s": 255.508, "to": 5.0}, {"from": 12.0, "time_s": 284.565, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1433`
- held_input_control_s: `357.79480700000033`
- dispatch_rate_hz: `4.783050444660139`
- dispatched_actions: `317`
- completed_actions: `324`
- cancelled_actions: `4`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.08117964415279556**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2278, "mean": 0.011847, "p95": 0.025211}, "decision_latency_s": {"count": 5996, "mean": 0.00729, "p95": 0.016696}, "observation_to_action_latency_s": {"count": 1911, "mean": 0.264253, "p95": 0.31311}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.054299, "p95": 0.104751}}` |
| effective_actions | `1916` |
| effective_actions_per_s | `1.596667` |
| model_calls | `119` |
| tokens | `{"completion_tokens": 34620, "prompt_tokens": 1914914, "total_tokens": 1949534}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 24}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 24}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 26}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 26}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 26}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 26}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 13, "minimal_coaching": 1, "strategy_reassessment": 16}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 13}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 16}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R06-20261205T024115Z_r01/asteroid_capitalist | 9.997512 | 10.00608 | `{"rgb_color_analysis": 10.006306}` | 0.065793 | 0 | `{"rgb_color_analysis": 0}` |
| V889R06-20261205T024115Z_r01/blarglike | 11.326678 | 11.305415 | `{"rgb_color_analysis": 11.305242}` | 0.055943 | 0 | `{"rgb_color_analysis": 0}` |
| V889R06-20261205T024115Z_r01/cavebots | 10.941232 | 11.088258 | `{"rgb_color_analysis": 11.088558}` | 0.055481 | 0 | `{"rgb_color_analysis": 0}` |
| V889R06-20261205T024115Z_r01/off_line | 19.999187 | 19.997778 | `{"rgb_color_analysis": 19.167226}` | 0.022311 | 0 | `{"rgb_color_analysis": 246}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R06-20261205T024115Z_r01/asteroid_capitalist | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889R06-20261205T024115Z_r01/blarglike | 0.1 | 0.1 | 0.0 | 0.0 |
| V889R06-20261205T024115Z_r01/cavebots | 0.1 | 0.1 | 0.0 | 0.0 |
| V889R06-20261205T024115Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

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

- Total: `144.571 MiB` (151594159 bytes)
- Bytes by category: `{"other": 2352, "recording": 0, "run_metadata": 14290529, "screenshots": 49457375, "trace": 87843903}`
- Instrumentation total / mean per decision: `1.994095 s` / `0.332571 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E05 | 300.0 | 300.0 | historical_context | False | 0.08798202091335894 | -0.006802376760563375 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.08777635584720443 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
