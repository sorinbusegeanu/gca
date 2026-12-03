# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1b` / `20261203_0704`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `193740973e0aee76395f072565e4f6162f12f220`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 0.0 | 0.0 | 0.754 | 1 | 1 | 0 |
| blarglike | partial | 0.0 | 0.0 | 0.719 | 1 | 1 | 0 |
| cavebots | partial | 0.0 | 0.0 | 1.932 | 1 | 1 | 0 |
| off_line | partial | 1.0 | 0.0012804097311139564 | 0.631 | 1 | 1 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 0.43089999999999995}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `5`
- dispatch_rate_hz: `11.603620329542819`
- dispatched_actions: `2`
- completed_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.36110000000000003}`
- lifecycle_state_percent: `{"title": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.36110000000000003`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `2`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2`
- dispatch_rate_hz: `5.5386319579063965`
- dispatched_actions: `1`
- completed_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 0.5894999999999999}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `8`
- dispatch_rate_hz: `13.570822731128077`
- dispatched_actions: `2`
- completed_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"title": 0.39720000000000005}`
- lifecycle_state_percent: `{"title": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.39720000000000005`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `2`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2`
- dispatch_rate_hz: `5.035246727089627`
- dispatched_actions: `1`
- completed_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.00032**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 6, "mean": 0.011286, "p95": 0.02713}, "decision_latency_s": {"count": 9, "mean": 0.046213, "p95": 0.064054}, "observation_to_action_latency_s": {"count": 5, "mean": 0.206239, "p95": 0.215771}, "screenshot_capture_latency_s": {"count": 13, "mean": 0.136845, "p95": 1.090635}}` |
| effective_actions | `5` |
| effective_actions_per_s | `1.23885` |
| model_calls | `4` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `4.036` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1f-run2 | controlled_comparison | True | 0.117481 | -0.117161 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.168636 |
