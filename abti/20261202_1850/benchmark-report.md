# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1d` / `20261202_1850`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1d-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `3023191cbd4bbeb1637799582b2bf2b328707d20`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 440.0 | 0.0763888888888889 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 4.0 | 0.003329633740288568 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 211.0 | 0.3516666666666667 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 71.0 | 0.09090909090909091 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6083}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2951`
- dispatch_rate_hz: `9.84952686557749`
- dispatched_actions: `1216`
- completed_actions: `970`
- request_payload_bytes_median: `9792`
- request_component_bytes_median: `{"command": 1878, "prompt": 7889}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3777, "uncertain": 298.18350000000004}`
- lifecycle_state_percent: `{"title": 0.46, "uncertain": 99.54}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `32.694099999999864`
- longest_lifecycle_without_input_s: `1.0175`
- cpu_suppressed_by_lifecycle: `164`
- recovery: `{"confirmed_lifecycle_dispatches": 107, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 16, "restart_attempts": 16, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2864`
- dispatch_rate_hz: `9.560650711774421`
- dispatched_actions: `1432`
- completed_actions: `1504`
- request_payload_bytes_median: `7738`
- request_component_bytes_median: `{"command": 1878, "prompt": 5835}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.61039999999997}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `7.060500000000005`
- longest_lifecycle_without_input_s: `0.9979000000000013`
- cpu_suppressed_by_lifecycle: `33`
- recovery: `{"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 6, "restart_attempts": 6, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3483`
- dispatch_rate_hz: `11.664027776661497`
- dispatched_actions: `1269`
- completed_actions: `631`
- request_payload_bytes_median: `10477`
- request_component_bytes_median: `{"command": 1878, "prompt": 8574}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 0.5833999999999993, "title": 6.1997, "uncertain": 292.8056}`
- lifecycle_state_percent: `{"recovery_exhausted": 0.19, "title": 2.07, "uncertain": 97.74}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `15.36369999999998`
- longest_lifecycle_without_input_s: `1.0167000000000002`
- cpu_suppressed_by_lifecycle: `77`
- recovery: `{"confirmed_lifecycle_dispatches": 18, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 11, "restart_attempts": 10, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3076`
- dispatch_rate_hz: `10.267409952378044`
- dispatched_actions: `955`
- completed_actions: `970`
- request_payload_bytes_median: `6276.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4373.0}`


Official aggregate: **0.130574**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4776, "mean": 0.006715, "p95": 0.019968}, "decision_latency_s": {"count": 5894, "mean": 0.045294, "p95": 0.066853}, "observation_to_action_latency_s": {"count": 3871, "mean": 0.204155, "p95": 0.215728}, "screenshot_capture_latency_s": {"count": 5894, "mean": 0.066066, "p95": 0.117557}}` |
| effective_actions | `4075` |
| effective_actions_per_s | `3.395833` |
| model_calls | `121` |
| tokens | `{"completion_tokens": 27926, "prompt_tokens": 1266724, "total_tokens": 1294650}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1b-control | controlled_comparison | True | 0.103708 | 0.026866 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.038382 |
