# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1` / `20261201_2119`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `269a936362daaefbf70bae9b8a4ff48f770e9eeb`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0.0 | 0.0 | 300.0 | 15 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 13 | 0 | 0 |
| cavebots | complete | 97.0 | 0.16166666666666665 | 300.0 | 11 | 0 | 0 |
| off_line | complete | 46.0 | 0.058898847631242 | 300.0 | 15 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"recovery_exhausted": 57.22550000000001, "title": 242.40740000000002}`
- lifecycle_state_percent: `{"recovery_exhausted": 19.1, "title": 80.9}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.63290000000006`
- longest_lifecycle_without_input_s: `61.60990000000001`
- cpu_suppressed_by_lifecycle: `1497`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 3, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `8`
- action_rejections: `0`
- physical_inputs: `12`
- dispatch_rate_hz: `0.040049006634451684`
- dispatched_actions: `4`
- completed_actions: `3`
- request_payload_bytes_median: `46133.5`
- request_component_bytes_median: `{"command": 2097.0, "prompt": 44011.5}`

### blarglike
- lifecycle_state_seconds: `{"recovery_exhausted": 292.78679999999997, "title": 6.770199999999997}`
- lifecycle_state_percent: `{"recovery_exhausted": 97.74, "title": 2.26}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.557`
- longest_lifecycle_without_input_s: `283.1979`
- cpu_suppressed_by_lifecycle: `1499`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 6, "recovery_exhaustions": 2, "recovery_failures": 2, "recovery_latency_s": [], "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `14`
- dispatch_rate_hz: `0.04673567968700448`
- dispatched_actions: `7`
- completed_actions: `1`
- request_payload_bytes_median: `58255.0`
- request_component_bytes_median: `{"command": 2097.0, "prompt": 56133.0}`

### cavebots
- lifecycle_state_seconds: `{"failure": 0.8147000000000446, "recovery_exhausted": 285.03869999999995, "title": 12.752599999999997}`
- lifecycle_state_percent: `{"failure": 0.27, "recovery_exhausted": 95.46, "title": 4.27}`
- lifecycle_transitions: `10`
- active_gameplay_s: `0`
- lifecycle_owned_s: `298.606`
- longest_lifecycle_without_input_s: `136.5023`
- cpu_suppressed_by_lifecycle: `1452`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 14, "recovery_exhaustions": 4, "recovery_failures": 4, "recovery_latency_s": [], "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `98`
- action_rejections: `0`
- physical_inputs: `33`
- dispatch_rate_hz: `0.11051351948721727`
- dispatched_actions: `14`
- completed_actions: `0`
- request_payload_bytes_median: `57777.5`
- request_component_bytes_median: `{"command": 2097.0, "prompt": 55655.5}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 292.6099, "title": 6.993699999999991}`
- lifecycle_state_percent: `{"recovery_exhausted": 97.67, "title": 2.33}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `299.60360000000003`
- longest_lifecycle_without_input_s: `157.79590000000002`
- cpu_suppressed_by_lifecycle: `1499`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 6, "recovery_exhaustions": 2, "recovery_failures": 2, "recovery_latency_s": [], "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `774`
- action_rejections: `0`
- physical_inputs: `14`
- dispatch_rate_hz: `0.04672841047303838`
- dispatched_actions: `7`
- completed_actions: `1`
- request_payload_bytes_median: `32839.0`
- request_component_bytes_median: `{"command": 2097.0, "prompt": 30717.0}`


Official aggregate: **0.055141**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 32, "mean": 0.010178, "p95": 0.032621}, "decision_latency_s": {"count": 5948, "mean": 0.045226, "p95": 0.065968}, "observation_to_action_latency_s": {"count": 5, "mean": 0.256771, "p95": 0.483915}, "screenshot_capture_latency_s": {"count": 5948, "mean": 0.066972, "p95": 0.124933}}` |
| effective_actions | `5` |
| effective_actions_per_s | `0.004167` |
| model_calls | `54` |
| tokens | `{"completion_tokens": 55977, "prompt_tokens": 1529455, "total_tokens": 1585432}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.0 | controlled_comparison | True | 0.15006 | -0.094919 |
| V8.0-corrected | controlled_comparison | True | 0.124728 | -0.06958700000000001 |
