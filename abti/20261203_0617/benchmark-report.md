# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.1f-run2` / `20261203_0617`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1f-coaching`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `193740973e0aee76395f072565e4f6162f12f220`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 260.0 | 0.04513888888888889 | 300.0 | 30 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 235.0 | 0.39166666666666666 | 300.0 | 30 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 30 | 0 | 0 |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.62829999999997}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `16.328300000000016`
- longest_lifecycle_without_input_s: `0.9889999999999972`
- cpu_suppressed_by_lifecycle: `74`
- recovery: `{"confirmed_lifecycle_dispatches": 16, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 8, "restart_attempts": 8, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2893`
- dispatch_rate_hz: `9.655296245381361`
- dispatched_actions: `1181`
- completed_actions: `822`
- request_payload_bytes_median: `15894`
- request_component_bytes_median: `{"command": 1878, "prompt": 13991}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3412, "uncertain": 298.1988}`
- lifecycle_state_percent: `{"title": 0.45, "uncertain": 99.55}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `22.70590000000002`
- longest_lifecycle_without_input_s: `0.9772`
- cpu_suppressed_by_lifecycle: `114`
- recovery: `{"confirmed_lifecycle_dispatches": 73, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 13, "restart_attempts": 13, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2918`
- dispatch_rate_hz: `9.741603792481804`
- dispatched_actions: `1459`
- completed_actions: `1501`
- request_payload_bytes_median: `10973`
- request_component_bytes_median: `{"command": 1878, "prompt": 9070}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 298.5824}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `2.0016999999999996`
- longest_lifecycle_without_input_s: `0.9986999999999995`
- cpu_suppressed_by_lifecycle: `10`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 1, "restart_attempts": 1, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `2966`
- dispatch_rate_hz: `9.933606267482611`
- dispatched_actions: `1109`
- completed_actions: `732`
- request_payload_bytes_median: `13801`
- request_component_bytes_median: `{"command": 1878, "prompt": 11898}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 6.0017, "title": 5.5981000000000005, "uncertain": 288.00479999999993}`
- lifecycle_state_percent: `{"recovery_exhausted": 2.0, "title": 1.87, "uncertain": 96.13}`
- lifecycle_transitions: `4`
- active_gameplay_s: `0`
- lifecycle_owned_s: `5.193800000000003`
- longest_lifecycle_without_input_s: `1.0009000000000001`
- cpu_suppressed_by_lifecycle: `26`
- recovery: `{"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 2, "restart_attempts": 1, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}`
- recognized_signatures: `0`
- action_rejections: `0`
- physical_inputs: `3188`
- dispatch_rate_hz: `10.640691097533217`
- dispatched_actions: `994`
- completed_actions: `994`
- request_payload_bytes_median: `7819`
- request_component_bytes_median: `{"command": 1878, "prompt": 5916}`


Official aggregate: **0.117481**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4678, "mean": 0.006461, "p95": 0.019667}, "decision_latency_s": {"count": 5856, "mean": 0.045856, "p95": 0.066722}, "observation_to_action_latency_s": {"count": 3920, "mean": 0.204671, "p95": 0.215871}, "screenshot_capture_latency_s": {"count": 5856, "mean": 0.073702, "p95": 0.12486}}` |
| effective_actions | `4049` |
| effective_actions_per_s | `3.374167` |
| model_calls | `120` |
| tokens | `{"completion_tokens": 21827, "prompt_tokens": 1529865, "total_tokens": 1551692}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Historical comparisons

| Reference | Classification | Compatible | Aggregate | Delta |
|---|---|---:|---:|---:|
| V8.1b-control-run2 | controlled_comparison | True | 0.143992 | -0.026511000000000007 |
| V8.1b | controlled_comparison | True | 0.168956 | -0.05147499999999999 |
