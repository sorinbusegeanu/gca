# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1b` / `20261202_1214`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `5a3f321ef6b4afa1c4e4a4b1d9186b2d581b7b1b`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 440.0 | 0.0763888888888889 | 300.0 | 29 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 296.0 | 0.49333333333333335 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 82.0 | 0.10499359795134443 | 300.0 | 31 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6108}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `23.16540000000005`
- longest_lifecycle_without_input_s: `1.0056000000000012`
- cpu_suppressed_by_lifecycle: `111`
- recovery: `{"confirmed_lifecycle_dispatches": 16, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 10, "restart_attempts": 10, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2640`
- dispatch_rate_hz: `8.811431363622406`
- dispatched_actions: `1088`
- completed_actions: `857`
- request_payload_bytes_median: `9346.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 7443.5}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3699, "uncertain": 298.2072}`
- lifecycle_state_percent: `{"title": 0.46, "uncertain": 99.54}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `18.00419999999999`
- longest_lifecycle_without_input_s: `1.0007000000000001`
- cpu_suppressed_by_lifecycle: `90`
- recovery: `{"confirmed_lifecycle_dispatches": 52, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 10, "restart_attempts": 10, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2914`
- dispatch_rate_hz: `9.727045224751826`
- dispatched_actions: `1457`
- completed_actions: `1495`
- request_payload_bytes_median: `5855.0`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 3952.0}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.57800000000003}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `10.587999999999994`
- longest_lifecycle_without_input_s: `0.9936000000000007`
- cpu_suppressed_by_lifecycle: `42`
- recovery: `{"confirmed_lifecycle_dispatches": 9, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 8, "restart_attempts": 8, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3610`
- dispatch_rate_hz: `12.090642981063574`
- dispatched_actions: `1292`
- completed_actions: `452`
- request_payload_bytes_median: `9888`
- request_component_bytes_median: `{"command": 1878, "prompt": 7985}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 8.0017, "title": 5.396699999999999, "uncertain": 286.1908}`
- lifecycle_state_percent: `{"recovery_exhausted": 2.67, "title": 1.8, "uncertain": 95.53}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `8.390200000000009`
- longest_lifecycle_without_input_s: `0.9996000000000005`
- cpu_suppressed_by_lifecycle: `42`
- recovery: `{"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 2, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 4, "restart_attempts": 3, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3598`
- dispatch_rate_hz: `12.009778723665606`
- dispatched_actions: `1122`
- completed_actions: `1125`
- request_payload_bytes_median: `5988.5`
- request_component_bytes_median: `{"command": 1878.0, "prompt": 4085.5}`


Official aggregate: **0.168956**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4906, "mean": 0.006228, "p95": 0.018534}, "decision_latency_s": {"count": 5905, "mean": 0.046162, "p95": 0.066403}, "observation_to_action_latency_s": {"count": 3821, "mean": 0.202942, "p95": 0.211971}, "screenshot_capture_latency_s": {"count": 5905, "mean": 0.068146, "p95": 0.116972}}` |
| effective_actions | `3929` |
| effective_actions_per_s | `3.274167` |
| model_calls | `120` |
| tokens | `{"completion_tokens": 22545, "prompt_tokens": 1455710, "total_tokens": 1478255}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1 | controlled_comparison | True | 0.086359 | 0.08259699999999999 |
| V8.0 | controlled_comparison | True | 0.15006 | 0.018895999999999996 |
